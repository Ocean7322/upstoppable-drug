import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'theme/app_theme.dart';
import 'services/database_service.dart';
import 'screens/home_screen.dart';
import 'screens/onboarding_screen.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  
  // 设置状态栏样式
  SystemChrome.setSystemUIOverlayStyle(const SystemUiOverlayStyle(
    statusBarColor: Colors.transparent,
    statusBarIconBrightness: Brightness.dark,
  ));
  
  runApp(const UnstoppableDrugsApp());
}

class UnstoppableDrugsApp extends StatelessWidget {
  const UnstoppableDrugsApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: '药不能停',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.theme,
      home: const AppEntry(),
    );
  }
}

/// 应用入口 - 检查是否需要显示引导页
class AppEntry extends StatefulWidget {
  const AppEntry({super.key});

  @override
  State<AppEntry> createState() => _AppEntryState();
}

class _AppEntryState extends State<AppEntry> {
  final DatabaseService _db = DatabaseService();
  bool _isLoading = true;
  bool _needsOnboarding = true;

  @override
  void initState() {
    super.initState();
    _checkOnboarding();
  }

  Future<void> _checkOnboarding() async {
    final user = await _db.getUser();
    setState(() {
      _needsOnboarding = user == null || !user.isOnboarded;
      _isLoading = false;
    });
  }

  void _onOnboardingComplete() {
    setState(() {
      _needsOnboarding = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    if (_isLoading) {
      return const Scaffold(
        body: Center(
          child: CircularProgressIndicator(
            strokeWidth: 1.5,
            color: AppTheme.textSecondary,
          ),
        ),
      );
    }

    if (_needsOnboarding) {
      return OnboardingScreen(onComplete: _onOnboardingComplete);
    }

    return const HomeScreen();
  }
}
