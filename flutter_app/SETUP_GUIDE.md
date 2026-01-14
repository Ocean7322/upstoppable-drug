# 药不能停 - iOS 开发快速指南

## 🚀 快速开始

### Windows 用户

由于 iOS 开发需要 macOS，Windows 用户有以下选择：

#### 方案 1: 使用云 Mac 服务（推荐新手）

1. **MacStadium** - https://www.macstadium.com
   - 按小时付费，适合偶尔使用
   
2. **MacinCloud** - https://www.macincloud.com
   - 按月付费，价格较低

3. **AWS EC2 Mac** - https://aws.amazon.com/ec2/instance-types/mac/
   - 按小时付费，需要 AWS 账号

#### 方案 2: 使用 CI/CD 服务（适合开发者）

1. **Codemagic** - https://codemagic.io
   - 免费额度够用
   - 支持自动构建和发布到 TestFlight

2. **GitHub Actions + macOS Runner**
   - 每月有免费配额
   
#### 方案 3: 找朋友帮忙

如果你有使用 Mac 的朋友，可以请他们帮忙构建。只需要：
1. 把这个 flutter_app 文件夹发给他们
2. 让他们按照下面的 Mac 指南操作

---

### Mac 用户

#### 1. 安装开发环境

```bash
# 安装 Homebrew（如果没有）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装 Flutter
brew install flutter

# 安装 CocoaPods（iOS 依赖管理）
sudo gem install cocoapods

# 检查环境
flutter doctor
```

#### 2. 安装 Xcode

1. 从 App Store 下载安装 Xcode
2. 打开 Xcode，接受许可协议
3. 安装命令行工具：
```bash
sudo xcode-select --install
```

#### 3. 初始化项目

```bash
# 进入项目目录
cd flutter_app

# 获取依赖
flutter pub get

# 创建完整的 iOS 项目结构
flutter create --platforms=ios .

# 进入 iOS 目录安装 CocoaPods 依赖
cd ios
pod install
cd ..
```

#### 4. 配置 iOS 项目

```bash
# 打开 Xcode
open ios/Runner.xcworkspace
```

在 Xcode 中：
1. 选择左侧的 "Runner" 项目
2. 选择 "Runner" target
3. 在 "General" 标签：
   - Display Name: 药不能停
   - Bundle Identifier: com.你的名字.unstoppabledrugs
4. 在 "Signing & Capabilities" 标签：
   - 勾选 "Automatically manage signing"
   - 选择你的开发团队

#### 5. 运行测试

```bash
# 在模拟器运行
flutter run

# 在真机运行（连接 iPhone）
flutter run -d <设备ID>
```

#### 6. 构建发布版本

```bash
# 构建 IPA 文件
flutter build ipa --release
```

---

## 📱 发布到 TestFlight

### 准备工作

1. **Apple Developer 账号** - https://developer.apple.com
   - 个人账号 $99/年
   - 公司账号 $299/年

2. **App Store Connect** - https://appstoreconnect.apple.com

### 创建应用

1. 登录 App Store Connect
2. 点击 "我的 App" → "+" → "新建 App"
3. 填写信息：
   - 平台: iOS
   - 名称: 药不能停
   - 主要语言: 简体中文
   - SKU: unstoppable-drugs-001 (自定义)
   - Bundle ID: 选择之前在 Xcode 配置的

### 上传构建

#### 方法 1: 使用 Transporter (推荐)

1. 从 App Store 下载 Transporter 应用
2. 登录你的 Apple ID
3. 把构建好的 `.ipa` 文件拖入 Transporter
4. 点击"交付"

#### 方法 2: 使用 Xcode

1. 在 Xcode 中：Product → Archive
2. 在 Organizer 窗口选择构建
3. 点击 "Distribute App"
4. 选择 "App Store Connect"
5. 按提示完成上传

### 配置 TestFlight

1. 在 App Store Connect 中选择你的应用
2. 点击 "TestFlight" 标签
3. 等待构建处理完成（约 10-30 分钟）
4. 填写测试信息（可选）
5. 添加测试人员

### 邀请测试人员

**内部测试员**（最多 100 人，即时生效）：
- 在 "用户和访问" 中添加为团队成员
- 自动有权访问所有 TestFlight 构建

**外部测试员**（最多 10,000 人，需要审核）：
1. 创建测试组
2. 添加测试员邮箱
3. 等待首次构建通过 Beta 审核（约 24-48 小时）

### 测试员安装

1. 测试员收到邮件邀请
2. 在 iPhone 上安装 TestFlight 应用
3. 打开邀请链接，接受邀请
4. 在 TestFlight 中安装应用

---

## 🎨 设计定制

### 修改配色

编辑 `lib/theme/app_theme.dart`：

```dart
// 主色调
static const Color background = Color(0xFFF8F8F8);  // 背景
static const Color surface = Color(0xFFFFFFFF);      // 卡片
static const Color accent = Color(0xFF4A4A4A);       // 强调

// 文字色
static const Color textPrimary = Color(0xFF2C2C2C);
static const Color textSecondary = Color(0xFF7A7A7A);
static const Color textTertiary = Color(0xFFB0B0B0);
```

### 修改应用图标

1. 准备 1024x1024 的图标图片
2. 使用 [App Icon Generator](https://appicon.co/) 生成各尺寸
3. 替换 `ios/Runner/Assets.xcassets/AppIcon.appiconset/` 中的文件

### 修改启动屏幕

1. 编辑 `ios/Runner/Base.lproj/LaunchScreen.storyboard`
2. 或使用 `flutter_native_splash` 包自动生成

---

## ❓ 常见问题

**Q: flutter doctor 报错怎么办？**
A: 按照报错提示逐一解决，常见问题：
- Android SDK 缺失：安装 Android Studio
- iOS 工具链缺失：安装 Xcode
- CocoaPods 问题：`sudo gem install cocoapods`

**Q: 构建失败怎么办？**
A: 尝试以下步骤：
```bash
flutter clean
flutter pub get
cd ios && pod install && cd ..
flutter build ios
```

**Q: 真机调试需要付费吗？**
A: 不需要！免费 Apple ID 就可以真机调试，只是：
- 应用 7 天后过期需要重装
- 不能发布到 App Store

**Q: TestFlight 测试需要付费吗？**
A: 需要 $99/年的 Apple Developer 账号

---

## 📞 获取帮助

- Flutter 官方文档：https://docs.flutter.dev
- iOS 开发文档：https://developer.apple.com/documentation
- Stack Overflow：搜索 `flutter ios` 相关问题

祝你开发顺利！💊
