# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Realistic CAS is a Fabric mod for Minecraft 26.3 (experimental/snapshot version) targeting Java 25. The project uses Fabric Loom for building and running the mod in development environments.

## Common Development Commands

### Building
```bash
./gradlew build              # Build the mod JAR
./gradlew clean              # Clean build artifacts
./gradlew jar                # Create JAR without running tests
```

### Running
```bash
./gradlew runClient          # Launch Minecraft client with the mod loaded
./gradlew runServer          # Launch Minecraft server with the mod loaded
```

### Source Generation
```bash
./gradlew genSources         # Decompile Minecraft sources (default decompiler)
./gradlew genSourcesWithVineflower  # Decompile using Vineflower
./gradlew genSourcesWithCfr         # Decompile using CFR
```

For split environment decompilation:
- `genClientOnlySources` / `genCommonSources` - Decompile client-only or common code separately

### Authentication
```bash
./gradlew microsoftLogin     # Log in with Microsoft account for multiplayer testing
./gradlew microsoftLogout    # Remove stored Microsoft credentials
```

## Project Architecture

### Split Environment Source Sets

The project uses **split environment source sets**, separating client and common (server) code:

- `src/main/java/` - Common code (runs on both client and server)
- `src/client/java/` - Client-only code (rendering, UI, client-specific logic)
- Loom automatically handles the split at build time

**Key implication**: Client-only code (like rendering or UI) must go in `src/client/`, not `src/main/`. Referencing client-only Minecraft classes from common code will cause crashes on dedicated servers.

### Package Structure

Base package: `realistic_cas`
- `realistic_cas.RealisticCAS` - Main mod initializer (common)
- `realistic_cas.client.RealisticCASClient` - Client-only initializer
- `realistic_cas.mixin.*` - Common mixins
- `realistic_cas.client.mixin.*` - Client-only mixins

### Mod Identifier

The mod ID is `realistic-cas` (with hyphen). Use the utility method for creating resource identifiers:

```java
RealisticCAS.id("path")  // Returns Identifier.fromNamespaceAndPath("realistic-cas", "path")
```

### Mixin Configuration

Two separate mixin configs for environment splitting:
- `realistic-cas.mixins.json` - Common mixins (package: `realistic_cas.mixin`)
- `realistic-cas.client.mixins.json` - Client mixins (package: `realistic_cas.client.mixin`)

Both require Java 25 compatibility level and enforce annotation requirements.

## Version Information

Current versions (see `gradle.properties`):
- Minecraft: 26.3 (experimental/snapshot)
- Fabric Loader: 0.20.1
- Fabric API: 0.168.0+26.3
- Java: 25
- Loom: 1.19-SNAPSHOT

**Note**: This targets experimental Minecraft and Java versions. Standard modding practices apply, but API changes may occur frequently.

## Building for Distribution

The `build` task produces:
- `build/libs/realistic-cas-1.0.0.jar` - The mod file
- `build/libs/realistic-cas-1.0.0-sources.jar` - Source code

The LICENSE file is automatically included in the JAR with a renamed filename.
