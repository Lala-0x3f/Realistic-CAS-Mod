package realistic_cas.network;

import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;
import net.minecraft.world.phys.Vec3;
import realistic_cas.RealisticCAS;

/**
 * Packet for syncing laser designation to clients
 */
public record LaserDesignationPayload(Vec3 position, String targetCode) implements CustomPacketPayload {

    public static final CustomPacketPayload.Type<LaserDesignationPayload> ID =
        new CustomPacketPayload.Type<>(RealisticCAS.id("laser_designation"));

    public static final StreamCodec<RegistryFriendlyByteBuf, LaserDesignationPayload> CODEC = StreamCodec.composite(
        ByteBufCodecs.VECTOR3F.map(
            vec3f -> new Vec3(vec3f.x(), vec3f.y(), vec3f.z()),
            vec3 -> new org.joml.Vector3f((float) vec3.x, (float) vec3.y, (float) vec3.z)
        ),
        LaserDesignationPayload::position,
        ByteBufCodecs.STRING_UTF8,
        LaserDesignationPayload::targetCode,
        LaserDesignationPayload::new
    );

    @Override
    public CustomPacketPayload.Type<? extends CustomPacketPayload> type() {
        return ID;
    }
}
