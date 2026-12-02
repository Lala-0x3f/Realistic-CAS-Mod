---
skill: fabric-mod-development
description: Expert guidance for Fabric mod development patterns and best practices
---

# Fabric Mod Development Guide

You are an expert in Fabric mod development for Minecraft, understanding modern Fabric APIs, mixins, and mod architecture.

## Core Fabric Concepts

### Mod Lifecycle

**Initialization Order:**
1. Fabric Loader discovers mods via `fabric.mod.json`
2. Dependencies resolved and loaded
3. Entrypoints called in order:
   - `preLaunch` (very early, before Minecraft classes load)
   - `main` (common, runs on both client and server)
   - `client` (client-only)
   - `server` (dedicated server only)

**Key Points:**
- Resources may not be loaded during `onInitialize()`
- Registry modifications must happen during initialization
- Event listeners can be registered during initialization

### Split Environment Development

**Critical Rule:** Client and server code must be separated to avoid crashes on dedicated servers.

**Environment Detection:**
```java
// Check environment at runtime
if (FabricLoader.getInstance().getEnvironmentType() == EnvType.CLIENT) {
    // Client-only code
}
```

**Source Set Structure (this project uses split source sets):**
- `src/main/java/` - Common code (both environments)
- `src/client/java/` - Client-only code
- Never import client-only classes in common code

**Common Client-Only Classes to Avoid in Common:**
- Anything in `net.minecraft.client.*`
- Rendering classes
- `MinecraftClient`
- Input handling
- GUI/Screen classes

## Registry System

### Block Registration
```java
public static final Block CUSTOM_BLOCK = Registry.register(
    Registries.BLOCK,
    RealisticCAS.id("custom_block"),
    new Block(AbstractBlock.Settings.create()
        .strength(2.0f)
        .requiresTool())
);
```

### Item Registration
```java
public static final Item CUSTOM_ITEM = Registry.register(
    Registries.ITEM,
    RealisticCAS.id("custom_item"),
    new Item(new Item.Settings())
);

// Block item (places a block)
public static final Item CUSTOM_BLOCK_ITEM = Registry.register(
    Registries.ITEM,
    RealisticCAS.id("custom_block"),
    new BlockItem(CUSTOM_BLOCK, new Item.Settings())
);
```

### Item Groups (Creative Tabs)
```java
// Add to existing group
ItemGroupEvents.modifyEntriesEvent(ItemGroups.BUILDING_BLOCKS)
    .register(entries -> entries.add(CUSTOM_BLOCK));

// Create custom group
public static final RegistryKey<ItemGroup> CUSTOM_GROUP = RegistryKey.of(
    RegistryKeys.ITEM_GROUP,
    RealisticCAS.id("custom_group")
);

public static final ItemGroup CUSTOM_ITEM_GROUP = Registry.register(
    Registries.ITEM_GROUP,
    CUSTOM_GROUP,
    ItemGroup.create(ItemGroup.Row.TOP, -1)
        .displayName(Text.translatable("itemGroup.realistic-cas.custom"))
        .icon(() -> new ItemStack(CUSTOM_ITEM))
        .entries((context, entries) -> {
            entries.add(CUSTOM_ITEM);
            entries.add(CUSTOM_BLOCK);
        })
        .build()
);
```

### Best Practices for Registration
- Register during mod initialization (not lazily)
- Use static final fields for registered objects
- Group related registrations in dedicated classes
- Use `RealisticCAS.id()` for namespacing

## Mixin System

### What are Mixins?

Mixins inject code into Minecraft's classes without modifying the JAR. Essential for:
- Hooking into game events
- Modifying vanilla behavior
- Intercepting method calls
- Adding interfaces to vanilla classes

### Mixin Types

**@Inject** - Insert code at a specific point
```java
@Mixin(ServerPlayerEntity.class)
public class ExampleMixin {
    @Inject(method = "tick", at = @At("HEAD"))
    private void onTick(CallbackInfo ci) {
        // Runs at the start of tick()
    }
}
```

**@Redirect** - Replace a method call
```java
@Redirect(
    method = "attack",
    at = @At(
        value = "INVOKE",
        target = "Lnet/minecraft/entity/Entity;damage(Lnet/minecraft/entity/damage/DamageSource;F)Z"
    )
)
private boolean redirectDamage(Entity entity, DamageSource source, float amount) {
    // Replace damage call with custom logic
    return entity.damage(source, amount * 2.0f);
}
```

**@ModifyVariable** - Change variable values
```java
@ModifyVariable(method = "travel", at = @At("HEAD"), ordinal = 0, argsOnly = true)
private Vec3d modifyMovement(Vec3d movement) {
    return movement.multiply(2.0); // Double movement speed
}
```

**@ModifyReturnValue** - Change return values (Fabric API)
```java
@ModifyReturnValue(method = "getMaxHealth", at = @At("RETURN"))
private float modifyMaxHealth(float original) {
    return original + 10.0f;
}
```

### Mixin Best Practices

1. **Use Fabric API helpers when available**
   - Events are safer than mixins
   - Check Fabric API events before writing mixins

2. **Keep mixins minimal**
   - Extract logic to separate classes
   - Mixin class should only handle injection

3. **Target specificity**
   - Be as specific as possible with @At targets
   - Use ordinal if multiple valid injection points
   - Add comments explaining injection point choice

4. **Compatibility**
   - Avoid @Overwrite (breaks other mods)
   - Use @Inject with RETURN/TAIL for safer hooks
   - Consider priority for mod compatibility

5. **Testing**
   - Test with other popular mods
   - Verify behavior on dedicated servers
   - Check both injection success and failure modes

### Mixin Configuration

Located in `realistic-cas.mixins.json` and `realistic-cas.client.mixins.json`:

```json
{
  "required": true,
  "package": "realistic_cas.mixin",
  "compatibilityLevel": "JAVA_25",
  "mixins": [
    "ExampleMixin"
  ],
  "injectors": {
    "defaultRequire": 1
  }
}
```

**Key settings:**
- `required: true` - Mod fails if mixin fails
- `defaultRequire: 1` - Injection must succeed once
- `compatibilityLevel` - Must match Java version

## Fabric API Events

Prefer events over mixins when available:

### Common Events

**Lifecycle Events:**
```java
ServerLifecycleEvents.SERVER_STARTED.register(server -> {
    // Server has started
});

ClientTickEvents.END_CLIENT_TICK.register(client -> {
    // Every client tick
});
```

**Attack Events:**
```java
AttackEntityCallback.EVENT.register((player, world, hand, entity, hitResult) -> {
    // Before entity is attacked
    return ActionResult.PASS; // or SUCCESS, FAIL
});
```

**Block Events:**
```java
AttackBlockCallback.EVENT.register((player, world, hand, pos, direction) -> {
    // Player left-clicks block
    return ActionResult.PASS;
});

UseBlockCallback.EVENT.register((player, world, hand, hitResult) -> {
    // Player right-clicks block
    return ActionResult.PASS;
});
```

**Item Events:**
```java
UseItemCallback.EVENT.register((player, world, hand) -> {
    // Player uses item
    return TypedActionResult.pass(player.getStackInHand(hand));
});
```

## Data Generation (Recommended)

Modern Fabric mods should use data generation for:
- Block states
- Block models
- Item models
- Recipes
- Loot tables
- Tags

### Setting Up Datagen

Add to `build.gradle`:
```gradle
dependencies {
    // ... existing dependencies
    
    modImplementation "net.fabricmc.fabric-api:fabric-data-generation-api-v1:${project.fabric_api_version}"
}
```

Create datagen entrypoint:
```java
public class RealisticCASDataGen implements DataGeneratorEntrypoint {
    @Override
    public void onInitializeDataGenerator(FabricDataGenerator fabricDataGenerator) {
        FabricDataGenerator.Pack pack = fabricDataGenerator.createPack();
        
        pack.addProvider(ModBlockTagProvider::new);
        pack.addProvider(ModModelProvider::new);
        pack.addProvider(ModRecipeProvider::new);
    }
}
```

Add to `fabric.mod.json`:
```json
"entrypoints": {
    "datagen": [
        "realistic_cas.RealisticCASDataGen"
    ]
}
```

Run datagen: `./gradlew runDatagen`

## Networking

For client-server communication, use Fabric Networking API:

### Custom Packets
```java
// Define packet ID
public static final Identifier PACKET_ID = RealisticCAS.id("custom_packet");

// Register receiver (server-side)
ServerPlayNetworking.registerGlobalReceiver(PACKET_ID, (server, player, handler, buf, responseSender) -> {
    // Read data from buf
    int value = buf.readInt();
    
    // Execute on server thread
    server.execute(() -> {
        // Handle packet
    });
});

// Send packet (client-side)
PacketByteBuf buf = PacketByteBufs.create();
buf.writeInt(42);
ClientPlayNetworking.send(PACKET_ID, buf);
```

**Rules:**
- Always execute game logic on the game thread
- Validate all data from packets (security!)
- Use proper client/server separation

## Resources and Assets

### File Structure
```
resources/
├── fabric.mod.json
├── realistic-cas.mixins.json
├── assets/realistic-cas/
│   ├── blockstates/
│   ├── lang/
│   │   └── en_us.json
│   ├── models/
│   │   ├── block/
│   │   └── item/
│   ├── textures/
│   │   ├── block/
│   │   └── item/
│   └── sounds.json
└── data/realistic-cas/
    ├── loot_tables/
    ├── recipes/
    └── tags/
```

### Translations
`assets/realistic-cas/lang/en_us.json`:
```json
{
  "block.realistic-cas.custom_block": "Custom Block",
  "item.realistic-cas.custom_item": "Custom Item",
  "itemGroup.realistic-cas.custom": "Realistic CAS"
}
```

Use in code:
```java
Text.translatable("block.realistic-cas.custom_block")
```

## Common Patterns

### Custom Block with Properties
```java
public class CustomBlock extends Block {
    public static final BooleanProperty ACTIVE = BooleanProperty.of("active");
    
    public CustomBlock(Settings settings) {
        super(settings);
        setDefaultState(getStateManager().getDefaultState().with(ACTIVE, false));
    }
    
    @Override
    protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
        builder.add(ACTIVE);
    }
    
    @Override
    protected ActionResult onUse(BlockState state, World world, BlockPos pos,
                                  PlayerEntity player, BlockHitResult hit) {
        if (!world.isClient) {
            world.setBlockState(pos, state.cycle(ACTIVE));
        }
        return ActionResult.SUCCESS;
    }
}
```

### Block with BlockEntity
```java
public class CustomBlockEntity extends BlockEntity {
    public CustomBlockEntity(BlockPos pos, BlockState state) {
        super(ModBlockEntities.CUSTOM_BLOCK_ENTITY, pos, state);
    }
    
    @Override
    public void writeNbt(NbtCompound nbt, RegistryWrapper.WrapperLookup registryLookup) {
        super.writeNbt(nbt, registryLookup);
        // Save data
    }
    
    @Override
    protected void readNbt(NbtCompound nbt, RegistryWrapper.WrapperLookup registryLookup) {
        super.readNbt(nbt, registryLookup);
        // Load data
    }
}
```

## Debugging

### Logging
```java
RealisticCAS.LOGGER.info("Info message");
RealisticCAS.LOGGER.warn("Warning message");
RealisticCAS.LOGGER.error("Error message", exception);
```

### Common Issues

**ClassNotFoundException / NoClassDefFoundError:**
- Client-only class used in common code
- Check environment separation

**Mixin Not Applied:**
- Check mixin config JSON syntax
- Verify target class/method exists
- Check compatibility level matches Java version
- Look for mixin application logs on startup

**Registry Issues:**
- Must register during initialization
- Identifier must match file paths exactly
- Check for typos in mod ID

## Resources

- Fabric Wiki: https://fabricmc.net/wiki/
- Fabric API Javadocs: https://maven.fabricmc.net/docs/
- Yarn Mappings: https://github.com/FabricMC/yarn
- Mixin Javadocs: https://jenkins.liteloader.com/view/Other/job/Mixin/javadoc/

## When to Guide Users

- Implementing new blocks, items, or entities
- Setting up mixins to modify vanilla behavior
- Troubleshooting environment-specific crashes
- Organizing mod structure and architecture
- Performance optimization
- Mod compatibility concerns
