# 药不能停 (Unstoppable Drugs)

一款极简风格的服药提醒应用 - 活人微死设计美学

## 设计理念

- **极简主义**：灰白配色，大量留白
- **低饱和度**：冷淡高级感
- **细线条**：精致的边框和分割
- **功能聚焦**：核心功能突出，次要功能弱化

## 功能特性

### 吃药! (Medication)
- 大按钮一键服药
- 支持多时段服药计划
- 药物库自动联想
- 闹钟提醒（待实现通知）

### 干饭! (Food) - 待开发
- 拍照记录饮食

### 趋势 (Trends) - 待开发
- 健康数据趋势分析

### 我 (Profile)
- 用户信息管理
- 服药统计

## 环境要求

- Flutter SDK 3.0+
- Dart SDK 3.0+
- iOS 12.0+ / Android 5.0+

## 开发指南

### 1. 安装 Flutter

**Windows:**
1. 下载 Flutter SDK: https://docs.flutter.dev/get-started/install/windows
2. 解压到 `C:\flutter`
3. 添加 `C:\flutter\bin` 到系统 PATH
4. 运行 `flutter doctor` 检查环境

**macOS:**
```bash
# 使用 Homebrew
brew install flutter

# 或下载安装包
# https://docs.flutter.dev/get-started/install/macos
```

### 2. 初始化项目

```bash
cd flutter_app

# 获取依赖
flutter pub get

# 检查环境
flutter doctor

# 运行调试
flutter run
```

### 3. iOS 构建 (需要 macOS)

```bash
# 打开 iOS 项目
open ios/Runner.xcworkspace

# 或命令行构建
flutter build ios
```

## iOS TestFlight 发布指南

### 前置条件

1. **macOS 电脑** - 必须使用 Mac 才能构建 iOS 应用
2. **Apple Developer 账号** - $99/年: https://developer.apple.com
3. **Xcode 14+** - 从 App Store 下载

### 发布步骤

#### 步骤 1: 配置项目

1. 打开 `ios/Runner.xcworkspace`
2. 选择 Runner target
3. 在 "Signing & Capabilities" 中:
   - 选择你的开发团队
   - 设置 Bundle Identifier (如: `com.yourname.unstoppabledrugs`)

#### 步骤 2: 创建 App Store Connect 应用

1. 登录 https://appstoreconnect.apple.com
2. 点击 "我的 App" → "+"
3. 填写应用信息:
   - 名称: 药不能停
   - 主要语言: 简体中文
   - Bundle ID: 选择之前配置的

#### 步骤 3: 构建并上传

```bash
# 在 flutter_app 目录下
flutter build ipa

# 使用 Transporter 上传
# 或使用 Xcode: Product → Archive → Distribute App
```

#### 步骤 4: 配置 TestFlight

1. 在 App Store Connect 中选择你的应用
2. 点击 "TestFlight" 标签
3. 等待构建处理完成（约10-30分钟）
4. 添加测试人员:
   - 内部测试: 添加团队成员
   - 外部测试: 创建测试组，添加邮箱

#### 步骤 5: 测试人员安装

1. 测试人员收到邮件邀请
2. 在 iPhone 上下载 TestFlight 应用
3. 接受邀请并安装应用

### 常见问题

**Q: 没有 Mac 怎么办？**
A: 可以考虑以下方案:
- 租用云 Mac 服务 (如 MacStadium, MacinCloud)
- 使用 GitHub Actions + Codemagic 等 CI/CD 服务
- 找有 Mac 的朋友帮忙构建

**Q: 如何实现推送通知？**
A: 需要在 Apple Developer 中配置推送证书，并在代码中集成 `flutter_local_notifications`

## 项目结构

```
lib/
├── main.dart                 # 应用入口
├── theme/
│   └── app_theme.dart        # 主题配置（活人微死风格）
├── models/
│   ├── user.dart             # 用户模型
│   ├── medication.dart       # 服药计划模型
│   └── medication_record.dart # 服药记录模型
├── services/
│   └── database_service.dart # SQLite 数据库操作
├── screens/
│   ├── home_screen.dart      # 主页（底部导航）
│   ├── onboarding_screen.dart # 用户引导页
│   ├── medication_screen.dart # 吃药!页面
│   ├── food_screen.dart      # 干饭!页面（待开发）
│   ├── trend_screen.dart     # 趋势页面（待开发）
│   └── profile_screen.dart   # 我的页面
└── widgets/
    ├── add_medication_sheet.dart   # 添加计划弹窗
    └── medication_list_sheet.dart  # 计划列表弹窗
```

## 待办事项

- [ ] 实现本地推送通知
- [ ] 干饭!页面 - 拍照记录饮食
- [ ] 趋势页面 - 数据可视化
- [ ] 健康数据同步 (Apple Health / Google Fit)
- [ ] 深色模式支持
- [ ] 多语言支持

## 许可证

MIT License
