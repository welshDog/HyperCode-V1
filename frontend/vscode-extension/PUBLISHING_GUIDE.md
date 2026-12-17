# 🚀 VS Code Extension Publishing Guide

This guide covers the complete process for publishing the **HyperCode Visual Syntax** extension to the VS Code Marketplace.

## 📋 Prerequisites

### Required Accounts & Tools
- **Visual Studio Code Marketplace Publisher Account** - Create at [marketplace.visualstudio.com](https://marketplace.visualstudio.com/manage)
- **Node.js** and **npm** installed (use Node.js 22 for the packaging tools)
- **VS Code** for testing
- **Git** for version control

### Before packaging

Follow [Setup](README.md#setup) through `npm run compile`. Run the commands below from `frontend/vscode-extension`. The manifest references `icon.png`, which is missing from a fresh checkout. Supply the project icon at that path before packaging.

```bash
# Install the VS Code extension CLI if needed
npm install -g @vscode/vsce

# Preview the files that will go into the package
vsce ls

# Build a VSIX using the version in package.json
vsce package
```

Test the generated VSIX locally using [Install from VSIX](README.md#from-vsix-manual). The examples below use publisher `HyperCode` and version `1.0.0` from `package.json`. Update the filename if the version changes.

## 🔧 Publishing Process

### 1. **Log in to the VS Code Marketplace**

Only continue if you are authorized to publish under the publisher ID in `package.json`.

```bash
# Log in to your publisher account
vsce login HyperCode
```

### 2. **Check publisher access**

```bash
# Verify the token for this publisher
vsce verify-pat HyperCode
```

### 3. **Publish the tested package**

```bash
vsce publish --packagePath hypercode-syntax-1.0.0.vsix
```

### 4. **Alternative: Manual Upload**

If automatic publishing fails, you can upload manually:

1. Go to [VS Code Marketplace](https://marketplace.visualstudio.com/manage)
2. Select your publisher account
3. Click **"New Extension"**
4. Upload `hypercode-syntax-1.0.0.vsix`
5. Fill in marketplace metadata

## 📊 Marketplace Metadata

### Extension Details
- **Name**: HyperCode Visual Syntax
- **ID**: HyperCode.hypercode-syntax
- **Publisher**: HyperCode
- **Version**: 1.0.0
- **Category**: Languages, Other

### Keywords for Discovery
- hypercode
- semantic syntax
- neurodiversity
- accessibility
- emoji
- visual programming
- cognitive load
- inclusive design

### Description Summary
```
🎨 Visual semantic syntax highlighting for neurodivergent developers with emoji-based annotations. Features visual clarity, reduced cognitive load, and accessibility-focused design.
```

## 🔍 Pre-Publishing Checklist

### ✅ **Technical Requirements**
- [ ] Extension compiles without errors
- [ ] All dependencies declared in package.json
- [ ] VSIX package under 5MB
- [ ] Icon is square (128x128 recommended)
- [ ] License file included
- [ ] README.md formatted correctly

### ✅ **Content Requirements**
- [ ] Extension name is unique
- [ ] Description is clear and concise
- [ ] Screenshots prepared (1280x640 recommended)
- [ ] Categories and keywords appropriate
- [ ] Version follows semantic versioning

### ✅ **Testing Requirements**
- [ ] Extension loads in VS Code
- [ ] All features work as documented
- [ ] No console errors or warnings
- [ ] Performance is acceptable
- [ ] Compatible with VS Code 1.85.0+

## 📸 Marketplace Assets

### Required Screenshots
1. **Main Feature Demo** - Show semantic annotations in action
2. **Auto-completion** - Show @ annotation suggestions
3. **Hover Information** - Show detailed hover tooltips
4. **Settings Panel** - Show configuration options

### Screenshot Guidelines
- **Size**: 1280x640 pixels
- **Format**: PNG
- **Content**: Clear, focused on features
- **Theme**: Use VS Code Dark theme for consistency

### Icon Specifications
- **Size**: 128x128 pixels
- **Format**: PNG
- **Design**: Clean, recognizable
- **Path**: `icon.png` beside `package.json`

## 🎯 Post-Publishing Tasks

### 1. **Verify Installation**
```bash
# Install from the Marketplace
code --install-extension HyperCode.hypercode-syntax

# Test in VS Code
# - Open a Python file
# - Type @ to see completions
# - Hover over annotations
```

### 2. **Update Documentation**
- [ ] Add installation badge to main README
- [ ] Update main project documentation
- [ ] Create release notes on GitHub
- [ ] Announce on social media

### 3. **Monitor Performance**
- [ ] Check download statistics
- [ ] Monitor user reviews
- [ ] Track issue reports
- [ ] Gather user feedback

## 🔄 Version Updates

### Update Process
```bash
# Update the version in package.json and document the changes in CHANGELOG.md
vsce package
```

Test the new VSIX and repeat the publishing steps using its new filename.

### Version Strategy
- **Patch (1.0.1)**: Bug fixes, small improvements
- **Minor (1.1.0)**: New features, language support
- **Major (2.0.0)**: Breaking changes, major redesigns

## 🚨 Troubleshooting

### Common Issues

#### **Login Problems**
```bash
# Refresh the credentials for this publisher
vsce logout HyperCode
vsce login HyperCode
```

#### **Package Size Issues**
```bash
# Check what's included
vsce ls

# Optimize .vscodeignore
# Remove unnecessary files
```

#### **Validation Errors**
- Check all required fields in package.json
- Verify icon format and size
- Ensure README.md has proper formatting
- Validate syntax highlighting rules

#### **Publishing Failures**
- Check network connection
- Verify publisher account status
- Ensure version number is incremented
- Clear npm cache if needed

## 📞 Support Resources

### Official Documentation
- [VS Code Extension API](https://code.visualstudio.com/api)
- [Publishing Guide](https://code.visualstudio.com/api/working-with-extensions/publishing-extension)
- [vsce Tool Documentation](https://github.com/microsoft/vscode-vsce)

### Community Support
- [VS Code Extension Development](https://github.com/microsoft/vscode-discussions)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-extension)
- [Discord](https://discord.gg/hypercode)

---

## Final checks

1. Complete the pre-publishing checklist and test the VSIX locally.
2. Log in to the VS Code Marketplace and publish the tested VSIX once.
3. Verify the installation from the Marketplace.
4. Announce the release to the community.

**Impact**: This extension will make HyperCode's neurodivergent-first design accessible to thousands of VS Code users, promoting inclusive development practices.

---

*Made with ❤️ for the neurodivergent developer community*
