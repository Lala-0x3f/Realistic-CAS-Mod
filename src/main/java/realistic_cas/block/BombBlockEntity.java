package realistic_cas.block;

import com.mojang.serialization.Codec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.game.ClientGamePacketListener;
import net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.storage.ValueInput;
import net.minecraft.world.level.storage.ValueOutput;
import org.jetbrains.annotations.Nullable;
import realistic_cas.entity.ModEntities;
import realistic_cas.util.BombType;

/**
 * Block entity for storing bomb data
 */
public class BombBlockEntity extends BlockEntity {
    private final BombType bombType;

    public BombBlockEntity(BlockPos pos, BlockState state, BombType bombType) {
        super(ModEntities.BOMB_BLOCK_ENTITY, pos, state);
        this.bombType = bombType;
    }

    public BombType getBombType() {
        return bombType;
    }

    @Override
    protected void saveAdditional(ValueOutput output) {
        super.saveAdditional(output);
        output.store("BombType", Codec.STRING, bombType.name());
    }

    @Override
    protected void loadAdditional(ValueInput input) {
        super.loadAdditional(input);
        // Bomb type is set in constructor, NBT reading is for validation
    }

    @Nullable
    @Override
    public Packet<ClientGamePacketListener> getUpdatePacket() {
        return ClientboundBlockEntityDataPacket.create(this);
    }

    @Override
    public CompoundTag getUpdateTag(HolderLookup.Provider registries) {
        return saveWithoutMetadata(registries);
    }
}
