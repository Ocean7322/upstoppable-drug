import 'package:flutter/material.dart';
import '../theme/app_theme.dart';

/// 干饭! 页面 - 待开发
class FoodScreen extends StatelessWidget {
  const FoodScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(
                Icons.restaurant_outlined,
                size: 80,
                color: AppTheme.textDisabled.withOpacity(0.3),
              ),
              const SizedBox(height: AppTheme.spacingL),
              Text(
                '干饭!',
                style: AppTheme.displayMedium.copyWith(
                  color: AppTheme.textDisabled,
                ),
              ),
              const SizedBox(height: AppTheme.spacingS),
              Text(
                '敬请期待',
                style: AppTheme.bodyMedium.copyWith(
                  color: AppTheme.textTertiary,
                ),
              ),
              const SizedBox(height: AppTheme.spacingXL),
              Text(
                '拍照记录每日饮食摄入',
                style: AppTheme.bodySmall,
              ),
            ],
          ),
        ),
      ),
    );
  }
}
