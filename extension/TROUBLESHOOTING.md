# 安装问题排查

## Windows 上 npm install 失败

### 问题 1：sharp 模块错误

**错误信息：**
```
Cannot find module '../build/Release/sharp-win32-x64.node'
```

**原因：** 使用 `--ignore-scripts` 安装时，`sharp` 的原生模块没有被编译。

**解决方案：**
```bash
cd extension
npm rebuild sharp
# 或者
npm install --foreground-scripts sharp
```

### 问题 2：@parcel/watcher 编译失败

错误信息显示需要 Visual Studio Build Tools 来编译原生模块。

### 解决方案

#### 方案 1：安装 Visual Studio Build Tools（推荐）

1. 下载并安装 [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022)
2. 安装时选择 "Desktop development with C++" 工作负载
3. 重新运行 `npm install`

#### 方案 2：使用 --ignore-scripts（临时方案）

跳过原生模块编译，但可能影响文件监听功能：

```bash
npm install --ignore-scripts
```

**注意**：这可能导致 `plasmo dev` 的文件监听功能不正常。

#### 方案 3：使用 Windows Build Tools（轻量级）

```bash
npm install --global windows-build-tools
```

然后重新运行 `npm install`

#### 方案 4：清理后重试

如果遇到权限错误（EPERM），先清理：

```bash
# 删除 node_modules 和 package-lock.json
rm -rf node_modules package-lock.json

# 重新安装
npm install
```

如果仍有权限问题，可能需要：
- 关闭所有可能占用文件的程序（IDE、文件管理器等）
- 以管理员身份运行终端

### 问题 3：缺少图标文件

**错误信息：**
```
Failed to resolve './gen-assets/icon16.plasmo.png'
```

**解决方案：**

在 `extension/assets/` 目录添加图标文件：
- `icon.png` (至少 128x128 像素，推荐 512x512)
- 或者创建 `icon16.png`, `icon48.png`, `icon128.png` 等不同尺寸

Plasmo 会自动生成所需尺寸的图标。

**临时解决方案：**
可以暂时忽略此错误，开发服务器仍会运行，但扩展可能没有图标。

### 推荐流程

1. 先尝试方案 4（清理重试）
2. 如果仍然失败，使用方案 1（安装 Build Tools）
3. 如果不想安装 Build Tools，使用方案 2（但功能可能受限）
4. 如果遇到 sharp 错误，运行 `npm rebuild sharp`
