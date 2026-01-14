import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import 'medication_screen.dart';
import 'food_screen.dart';
import 'trend_screen.dart';
import 'profile_screen.dart';

/// 主页面 - 底部导航
class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _currentIndex = 0;

  final List<Widget> _screens = const [
    MedicationScreen(),
    FoodScreen(),
    TrendScreen(),
    ProfileScreen(),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: IndexedStack(
        index: _currentIndex,
        children: _screens,
      ),
      bottomNavigationBar: _buildBottomNav(),
    );
  }

  Widget _buildBottomNav() {
    return Container(
      decoration: BoxDecoration(
        color: AppTheme.surface,
        border: Border(
          top: BorderSide(color: AppTheme.border, width: 0.5),
        ),
      ),
      child: SafeArea(
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 8),
          child: Row(
            children: [
              _buildNavItem(0, '吃药!', Icons.medication_outlined, Icons.medication),
              _buildNavItem(1, '干饭!', Icons.restaurant_outlined, Icons.restaurant, disabled: true),
              _buildNavItem(2, '趋势', Icons.trending_up_outlined, Icons.trending_up, disabled: true),
              _buildNavItem(3, '我', Icons.person_outline, Icons.person),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildNavItem(int index, String label, IconData icon, IconData activeIcon, {bool disabled = false}) {
    final isActive = _currentIndex == index;

    return Expanded(
      child: GestureDetector(
        onTap: disabled ? null : () => setState(() => _currentIndex = index),
        behavior: HitTestBehavior.opaque,
        child: Opacity(
          opacity: disabled ? 0.3 : 1,
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Icon(
                isActive ? activeIcon : icon,
                size: 24,
                color: isActive ? AppTheme.textPrimary : AppTheme.textDisabled,
              ),
              const SizedBox(height: 4),
              Text(
                label,
                style: TextStyle(
                  fontSize: 10,
                  fontWeight: isActive ? FontWeight.w500 : FontWeight.w400,
                  color: isActive ? AppTheme.textPrimary : AppTheme.textDisabled,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
