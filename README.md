# Realistic CAS (Close Air Support) Mod

A Minecraft Fabric mod that adds realistic Close Air Support systems, including laser designators, GPS targeting, and authentic GBU-series guided munitions.

## Features

### Targeting Systems

#### Laser Designators
- **LLDR** - Lightweight handheld designator (100m range, high shake)
- **LLDR 2H** - Two-handed designator (150m range, medium shake)
- **GLTD II** - Tripod-mounted (300m range, requires crouch)
- **GLTD III** - Advanced tripod (400m range, high precision)
- **JTAC LTD** - Military-grade designator (500m range, maximum precision)

#### Coordinate Designator
- Point-and-lock GPS targeting system
- Records fixed coordinates for GPS-guided munitions
- No continuous designation required

#### CAS Radio
- Call in airstrikes with designated targets
- Works with both laser and GPS targets
- Supports all bomb types

### GBU Series Munitions

The mod includes 18 authentic guided bomb units:

#### Paveway Series (Laser-Guided)
- **GBU-2/B** - Paveway I (750 lbs)
- **GBU-5/B** - Paveway I (2000 lbs)
- **GBU-10/B** - Paveway II (2000 lbs)
- **GBU-12/B** - Paveway II (500 lbs)
- **GBU-16/B** - Paveway II (1000 lbs)
- **GBU-24/B** - Paveway III (2000 lbs, penetrator)

#### JDAM Series (GPS-Guided)
- **GBU-29/B** - JDAM (1000 lbs)
- **GBU-30/B** - JDAM (500 lbs)
- **GBU-31/B** - JDAM (2000 lbs)
- **GBU-32/B** - JDAM (1000 lbs)

#### Small Diameter Bombs
- **GBU-39/B** - SDB (250 lbs, GPS/INS)
- **GBU-53/B** - SDB II (250 lbs, multi-mode)

#### Dual-Mode (Laser + GPS)
- **GBU-48/B** - Enhanced Paveway II (500 lbs)
- **GBU-49/B** - Enhanced Paveway III (2000 lbs, penetrator)

#### Special Munitions
- **GBU-57/B** - Massive Ordnance Penetrator (30,000 lbs, extreme penetration)
- **GBU-62/B** - QuickStrike-ER (500 lbs, cluster)
- **GBU-64/B** - WCMD (500 lbs)
- **GBU-72/B** - Advanced 5K Penetrator (500 lbs)

### Bomb Characteristics

Each bomb has realistic properties:
- **Weight** - Affects explosion power
- **Guidance Type** - Laser, GPS, or dual-mode
- **Penetrator** - Can burrow through terrain before exploding
- **Cluster** - Releases submunitions over wide area
- **Speed** - Based on real terminal velocity

### Usage

1. **Designate Target**
   - Use laser designator (hold right-click on target)
   - Or use coordinate designator (right-click to lock coordinates)

2. **Call Airstrike**
   - Hold radio in one hand
   - Hold bomb in other hand
   - Right-click to launch

3. **Decorative Placement**
   - Right-click ground with bomb (without radio)
   - Places bomb as decorative block

## Technical Details

### Requirements
- Minecraft: 26.3 (experimental/snapshot)
- Fabric Loader: 0.20.1+
- Fabric API: 0.168.0+26.3
- Java: 25

### Building

```bash
./gradlew build
```

Output: `build/libs/realistic-cas-1.0.0.jar`

### Development

```bash
# Run client
./gradlew runClient

# Run server
./gradlew runServer

# Generate sources
./gradlew genSources
```

## Project Structure

```
realistic_cas/
├── item/           - Designators, radio, bomb items
├── block/          - Decorative bomb blocks
├── entity/         - Flying bomb entities
├── util/           - Bomb types, targeting system
├── network/        - Multiplayer synchronization
└── client/         - Client-side rendering
```

## TODO / Future Development

- [ ] Add 3D models for all bombs (Blockbench)
- [ ] Create realistic textures based on reference photos
- [ ] Add HUD overlay for targeting information
- [ ] Implement radio UI with bomb selection menu
- [ ] Add aircraft flyby sounds
- [ ] Add smoke trails and contrails
- [ ] Implement CEP (Circular Error Probable) for guidance accuracy
- [ ] Add ECM (Electronic Countermeasures) gameplay
- [ ] Create datapack support for custom munitions
- [ ] Add config file for balancing

## Contributing

Texture artists and 3D modelers are especially welcome! Each bomb needs:
- Item texture (16x16 or 32x32)
- Block model and texture
- Entity model and texture
- Based on real-world reference images

## License

[Insert License Here]

## Credits

Created by Lala-0x3f

Based on real-world military systems. All bomb designations and characteristics are approximations for gameplay purposes.
