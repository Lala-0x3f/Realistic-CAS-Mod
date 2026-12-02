#!/bin/bash

# Quick Fix Script for Realistic CAS Mod
# This script downgrades to Minecraft 1.21.4 (stable) for easier development

echo "================================================"
echo "Realistic CAS Mod - Quick Fix Script"
echo "================================================"
echo ""
echo "This will switch from Minecraft 26.3 (experimental)"
echo "to Minecraft 1.21.4 (stable) with Yarn mappings."
echo ""
read -p "Continue? (y/n) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled."
    exit 1
fi

echo ""
echo "Backing up gradle.properties..."
cp gradle.properties gradle.properties.backup

echo "Updating gradle.properties..."
cat > gradle.properties << 'EOF'
# Done to increase the memory available to gradle.
org.gradle.jvmargs=-Xmx1G
org.gradle.parallel=true
org.gradle.configuration-cache=true

# Fabric Properties
# check these on https://fabricmc.net/develop
minecraft_version=1.21.4
loader_version=0.16.9
loom_version=1.19-SNAPSHOT

# Mod Properties
version=1.0.0
group=realistic_cas

# Dependencies
fabric_api_version=0.110.5+1.21.4
EOF

echo "✓ Updated to Minecraft 1.21.4"
echo ""
echo "Cleaning old build cache..."
./gradlew clean --no-daemon

echo ""
echo "Generating new sources (this may take a minute)..."
./gradlew genSources --no-daemon

echo ""
echo "================================================"
echo "✓ Quick fix complete!"
echo "================================================"
echo ""
echo "Next steps:"
echo "  1. Run: ./gradlew build"
echo "  2. Test: ./gradlew runClient"
echo ""
echo "If build fails, see BUILD_FIX_GUIDE.md"
echo ""
