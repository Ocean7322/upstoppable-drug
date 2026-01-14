import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../services/database_service.dart';
import '../models/user.dart';

/// 用户引导/注册页面
class OnboardingScreen extends StatefulWidget {
  final VoidCallback onComplete;

  const OnboardingScreen({super.key, required this.onComplete});

  @override
  State<OnboardingScreen> createState() => _OnboardingScreenState();
}

class _OnboardingScreenState extends State<OnboardingScreen> {
  final DatabaseService _db = DatabaseService();
  final _formKey = GlobalKey<FormState>();

  String _nickname = '';
  String _gender = 'male';
  DateTime _birthDate = DateTime(1990, 1, 1);
  double _height = 170;
  double _weight = 60;
  bool _isLoading = false;

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    _formKey.currentState!.save();

    setState(() => _isLoading = true);

    try {
      final user = await _db.getUser();
      if (user != null) {
        final updatedUser = user.copyWith(
          nickname: _nickname,
          gender: _gender,
          birthDate: _birthDate,
          height: _height,
          weight: _weight,
          isOnboarded: true,
        );
        await _db.updateUser(updatedUser);
      }
      widget.onComplete();
    } finally {
      if (mounted) {
        setState(() => _isLoading = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(AppTheme.spacingL),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const SizedBox(height: AppTheme.spacingXXL),

                // Logo和标题
                Center(
                  child: Column(
                    children: [
                      Container(
                        width: 80,
                        height: 80,
                        decoration: BoxDecoration(
                          color: AppTheme.surfaceVariant,
                          borderRadius: BorderRadius.circular(20),
                        ),
                        child: const Center(
                          child: Text(
                            '💊',
                            style: TextStyle(fontSize: 36),
                          ),
                        ),
                      ),
                      const SizedBox(height: AppTheme.spacingM),
                      Text(
                        '药不能停',
                        style: AppTheme.displayMedium.copyWith(
                          fontWeight: FontWeight.w300,
                          letterSpacing: 2,
                        ),
                      ),
                      const SizedBox(height: AppTheme.spacingS),
                      Text(
                        '让我们先了解一下你',
                        style: AppTheme.bodyMedium,
                      ),
                    ],
                  ),
                ),

                const SizedBox(height: AppTheme.spacingXXL),

                // 昵称
                Text('昵称', style: AppTheme.labelMedium),
                const SizedBox(height: AppTheme.spacingS),
                TextFormField(
                  decoration: const InputDecoration(
                    hintText: '请输入你的昵称',
                  ),
                  validator: (value) {
                    if (value == null || value.isEmpty) {
                      return '请输入昵称';
                    }
                    return null;
                  },
                  onSaved: (value) => _nickname = value ?? '',
                ),

                const SizedBox(height: AppTheme.spacingL),

                // 性别
                Text('性别', style: AppTheme.labelMedium),
                const SizedBox(height: AppTheme.spacingS),
                Row(
                  children: [
                    _buildGenderOption('male', '男'),
                    const SizedBox(width: AppTheme.spacingM),
                    _buildGenderOption('female', '女'),
                    const SizedBox(width: AppTheme.spacingM),
                    _buildGenderOption('other', '其他'),
                  ],
                ),

                const SizedBox(height: AppTheme.spacingL),

                // 出生日期
                Text('出生日期', style: AppTheme.labelMedium),
                const SizedBox(height: AppTheme.spacingS),
                GestureDetector(
                  onTap: () async {
                    final date = await showDatePicker(
                      context: context,
                      initialDate: _birthDate,
                      firstDate: DateTime(1920),
                      lastDate: DateTime.now(),
                    );
                    if (date != null) {
                      setState(() => _birthDate = date);
                    }
                  },
                  child: Container(
                    padding: const EdgeInsets.symmetric(
                      horizontal: AppTheme.spacingM,
                      vertical: 14,
                    ),
                    decoration: BoxDecoration(
                      color: AppTheme.surfaceVariant,
                      borderRadius: BorderRadius.circular(AppTheme.radiusM),
                    ),
                    child: Row(
                      children: [
                        Text(
                          '${_birthDate.year}年${_birthDate.month}月${_birthDate.day}日',
                          style: AppTheme.bodyLarge,
                        ),
                        const Spacer(),
                        const Icon(
                          Icons.calendar_today_outlined,
                          size: 18,
                          color: AppTheme.textTertiary,
                        ),
                      ],
                    ),
                  ),
                ),

                const SizedBox(height: AppTheme.spacingL),

                // 身高体重
                Row(
                  children: [
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text('身高 (cm)', style: AppTheme.labelMedium),
                          const SizedBox(height: AppTheme.spacingS),
                          TextFormField(
                            initialValue: _height.toString(),
                            keyboardType: TextInputType.number,
                            decoration: const InputDecoration(
                              hintText: '170',
                            ),
                            onSaved: (value) {
                              _height = double.tryParse(value ?? '') ?? 170;
                            },
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(width: AppTheme.spacingM),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text('体重 (kg)', style: AppTheme.labelMedium),
                          const SizedBox(height: AppTheme.spacingS),
                          TextFormField(
                            initialValue: _weight.toString(),
                            keyboardType: TextInputType.number,
                            decoration: const InputDecoration(
                              hintText: '60',
                            ),
                            onSaved: (value) {
                              _weight = double.tryParse(value ?? '') ?? 60;
                            },
                          ),
                        ],
                      ),
                    ),
                  ],
                ),

                const SizedBox(height: AppTheme.spacingXXL),

                // 提交按钮
                ElevatedButton(
                  onPressed: _isLoading ? null : _submit,
                  child: _isLoading
                      ? const SizedBox(
                          width: 20,
                          height: 20,
                          child: CircularProgressIndicator(
                            strokeWidth: 1.5,
                            color: Colors.white,
                          ),
                        )
                      : const Text('开始使用'),
                ),

                const SizedBox(height: AppTheme.spacingXL),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildGenderOption(String value, String label) {
    final isSelected = _gender == value;
    return Expanded(
      child: GestureDetector(
        onTap: () => setState(() => _gender = value),
        child: Container(
          padding: const EdgeInsets.symmetric(vertical: 12),
          decoration: BoxDecoration(
            color: isSelected ? AppTheme.accent : AppTheme.surfaceVariant,
            borderRadius: BorderRadius.circular(AppTheme.radiusM),
          ),
          child: Center(
            child: Text(
              label,
              style: AppTheme.bodyMedium.copyWith(
                color: isSelected ? Colors.white : AppTheme.textSecondary,
              ),
            ),
          ),
        ),
      ),
    );
  }
}
