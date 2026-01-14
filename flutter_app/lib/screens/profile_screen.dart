import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../services/database_service.dart';
import '../models/user.dart';

/// 我的页面
class ProfileScreen extends StatefulWidget {
  const ProfileScreen({super.key});

  @override
  State<ProfileScreen> createState() => _ProfileScreenState();
}

class _ProfileScreenState extends State<ProfileScreen> {
  final DatabaseService _db = DatabaseService();
  User? _user;
  Map<String, dynamic> _stats = {};
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadData();
  }

  Future<void> _loadData() async {
    final user = await _db.getUser();
    final stats = await _db.getStatistics(30);
    
    setState(() {
      _user = user;
      _stats = stats;
      _isLoading = false;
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

    return Scaffold(
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(AppTheme.spacingM),
          child: Column(
            children: [
              const SizedBox(height: AppTheme.spacingL),
              _buildUserCard(),
              const SizedBox(height: AppTheme.spacingL),
              _buildHealthCard(),
              const SizedBox(height: AppTheme.spacingL),
              _buildStatsCard(),
              const SizedBox(height: AppTheme.spacingXXL),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildUserCard() {
    final genderIcon = {
      'male': '👨',
      'female': '👩',
      'other': '🧑',
    }[_user?.gender] ?? '🧑';

    return Container(
      padding: const EdgeInsets.all(AppTheme.spacingL),
      decoration: BoxDecoration(
        color: AppTheme.surface,
        borderRadius: BorderRadius.circular(AppTheme.radiusXL),
        border: Border.all(color: AppTheme.border, width: 0.5),
      ),
      child: Column(
        children: [
          // 头像
          Container(
            width: 80,
            height: 80,
            decoration: BoxDecoration(
              color: AppTheme.surfaceVariant,
              shape: BoxShape.circle,
            ),
            child: Center(
              child: Text(
                genderIcon,
                style: const TextStyle(fontSize: 36),
              ),
            ),
          ),
          const SizedBox(height: AppTheme.spacingM),
          
          // 昵称
          Text(
            _user?.nickname ?? '未设置昵称',
            style: AppTheme.titleLarge,
          ),
        ],
      ),
    );
  }

  Widget _buildHealthCard() {
    return Container(
      padding: const EdgeInsets.all(AppTheme.spacingL),
      decoration: BoxDecoration(
        color: AppTheme.surface,
        borderRadius: BorderRadius.circular(AppTheme.radiusXL),
        border: Border.all(color: AppTheme.border, width: 0.5),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('健康信息', style: AppTheme.labelMedium),
          const SizedBox(height: AppTheme.spacingM),
          Row(
            children: [
              _buildStatItem('身高', '${_user?.height.toInt() ?? 0}', 'cm'),
              _buildStatItem('体重', '${_user?.weight.toInt() ?? 0}', 'kg'),
              _buildStatItem('年龄', '${_user?.age ?? '-'}', '岁'),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildStatsCard() {
    return Container(
      padding: const EdgeInsets.all(AppTheme.spacingL),
      decoration: BoxDecoration(
        color: AppTheme.surface,
        borderRadius: BorderRadius.circular(AppTheme.radiusXL),
        border: Border.all(color: AppTheme.border, width: 0.5),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('近30天服药统计', style: AppTheme.labelMedium),
          const SizedBox(height: AppTheme.spacingM),
          Row(
            children: [
              _buildStatItem(
                '服药率',
                '${_stats['rate'] ?? 0}',
                '%',
                valueColor: AppTheme.success,
              ),
              _buildStatItem(
                '已服用',
                '${_stats['taken'] ?? 0}',
                '次',
                valueColor: AppTheme.info,
              ),
              _buildStatItem(
                '漏服',
                '${_stats['missed'] ?? 0}',
                '次',
                valueColor: AppTheme.warning,
              ),
            ],
          ),
        ],
      ),
    );
  }

  Widget _buildStatItem(String label, String value, String unit, {Color? valueColor}) {
    return Expanded(
      child: Column(
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              Text(
                value,
                style: AppTheme.displayMedium.copyWith(
                  color: valueColor ?? AppTheme.textPrimary,
                  fontWeight: FontWeight.w500,
                ),
              ),
              Padding(
                padding: const EdgeInsets.only(bottom: 4),
                child: Text(
                  unit,
                  style: AppTheme.bodySmall,
                ),
              ),
            ],
          ),
          const SizedBox(height: 4),
          Text(
            label,
            style: AppTheme.bodySmall,
          ),
        ],
      ),
    );
  }
}
