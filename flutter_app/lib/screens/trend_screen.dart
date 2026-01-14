import 'package:flutter/material.dart';
import '../theme/app_theme.dart';

/// 趋势页面 - 待开发
class TrendScreen extends StatelessWidget {
  const TrendScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(
                Icons.trending_up_outlined,
                size: 80,
                color: AppTheme.textDisabled.withOpacity(0.3),
              ),
              const SizedBox(height: AppTheme.spacingL),
              Text(
                '趋势',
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
                '健康数据趋势分析',
                style: AppTheme.bodySmall,
              ),
            ],
          ),
        ),
      ),
    );
  }
}
