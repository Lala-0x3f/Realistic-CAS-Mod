package realistic_cas.item;

import net.fabricmc.fabric.api.creativetab.v1.CreativeModeTabEvents;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.item.CreativeModeTabs;
import net.minecraft.world.item.Item;
import realistic_cas.RealisticCAS;
import realistic_cas.util.BombType;

import java.util.function.Function;

/**
 * Registers all mod items
 */
public class ModItems {
    // Laser Designators
    public static final Item LLDR = register("lldr",
        properties -> new LaserDesignatorItem(properties.stacksTo(1), LaserDesignatorType.LLDR));
    public static final Item LLDR_2H = register("lldr_2h",
        properties -> new LaserDesignatorItem(properties.stacksTo(1), LaserDesignatorType.LLDR_2H));
    public static final Item GLTD_II = register("gltd_ii",
        properties -> new LaserDesignatorItem(properties.stacksTo(1), LaserDesignatorType.GLTD_II));
    public static final Item GLTD_III = register("gltd_iii",
        properties -> new LaserDesignatorItem(properties.stacksTo(1), LaserDesignatorType.GLTD_III));
    public static final Item JTAC_LTD = register("jtac_ltd",
        properties -> new LaserDesignatorItem(properties.stacksTo(1), LaserDesignatorType.JTAC_LTD));

    // Coordinate Designator
    public static final Item COORDINATE_DESIGNATOR = register("coordinate_designator",
        properties -> new CoordinateDesignatorItem(properties.stacksTo(1)));

    // Radio
    public static final Item RADIO = register("radio",
        properties -> new RadioItem(properties.stacksTo(1)));

    // Bombs - Register all GBU types
    public static final Item BOMB_GBU_2 = registerBomb(BombType.GBU_2);
    public static final Item BOMB_GBU_5 = registerBomb(BombType.GBU_5);
    public static final Item BOMB_GBU_10 = registerBomb(BombType.GBU_10);
    public static final Item BOMB_GBU_12 = registerBomb(BombType.GBU_12);
    public static final Item BOMB_GBU_16 = registerBomb(BombType.GBU_16);
    public static final Item BOMB_GBU_24 = registerBomb(BombType.GBU_24);
    public static final Item BOMB_GBU_28 = registerBomb(BombType.GBU_28);
    public static final Item BOMB_GBU_29 = registerBomb(BombType.GBU_29);
    public static final Item BOMB_GBU_30 = registerBomb(BombType.GBU_30);
    public static final Item BOMB_GBU_31 = registerBomb(BombType.GBU_31);
    public static final Item BOMB_GBU_32 = registerBomb(BombType.GBU_32);
    public static final Item BOMB_GBU_39 = registerBomb(BombType.GBU_39);
    public static final Item BOMB_GBU_48 = registerBomb(BombType.GBU_48);
    public static final Item BOMB_GBU_49 = registerBomb(BombType.GBU_49);
    public static final Item BOMB_GBU_53 = registerBomb(BombType.GBU_53);
    public static final Item BOMB_GBU_57 = registerBomb(BombType.GBU_57);
    public static final Item BOMB_GBU_62 = registerBomb(BombType.GBU_62);
    public static final Item BOMB_GBU_64 = registerBomb(BombType.GBU_64);
    public static final Item BOMB_GBU_72 = registerBomb(BombType.GBU_72);

    private static Item register(String id, Function<Item.Properties, Item> itemFactory) {
        ResourceKey<Item> itemKey = ResourceKey.create(Registries.ITEM, RealisticCAS.id(id));
        Item item = itemFactory.apply(new Item.Properties().setId(itemKey));
        return Registry.register(BuiltInRegistries.ITEM, RealisticCAS.id(id), item);
    }

    private static Item registerBomb(BombType type) {
        return register(type.getId(), properties -> new BombItem(properties.stacksTo(1), type));
    }

    public static void register() {
        RealisticCAS.LOGGER.info("Registering items for " + RealisticCAS.MOD_ID);

        // Add items to creative tab
        CreativeModeTabEvents.modifyOutputEvent(CreativeModeTabs.TOOLS_AND_UTILITIES).register(entries -> {
            entries.accept(LLDR);
            entries.accept(LLDR_2H);
            entries.accept(GLTD_II);
            entries.accept(GLTD_III);
            entries.accept(JTAC_LTD);
            entries.accept(COORDINATE_DESIGNATOR);
            entries.accept(RADIO);
        });

        CreativeModeTabEvents.modifyOutputEvent(CreativeModeTabs.COMBAT).register(entries -> {
            entries.accept(BOMB_GBU_2);
            entries.accept(BOMB_GBU_5);
            entries.accept(BOMB_GBU_10);
            entries.accept(BOMB_GBU_12);
            entries.accept(BOMB_GBU_16);
            entries.accept(BOMB_GBU_24);
            entries.accept(BOMB_GBU_28);
            entries.accept(BOMB_GBU_29);
            entries.accept(BOMB_GBU_30);
            entries.accept(BOMB_GBU_31);
            entries.accept(BOMB_GBU_32);
            entries.accept(BOMB_GBU_39);
            entries.accept(BOMB_GBU_48);
            entries.accept(BOMB_GBU_49);
            entries.accept(BOMB_GBU_53);
            entries.accept(BOMB_GBU_57);
            entries.accept(BOMB_GBU_62);
            entries.accept(BOMB_GBU_64);
            entries.accept(BOMB_GBU_72);
        });
    }
}
