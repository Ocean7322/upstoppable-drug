import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../services/database_service.dart';
import '../models/medication.dart';

/// 添加服药计划底部弹窗
class AddMedicationSheet extends StatefulWidget {
  final VoidCallback onAdd;

  const AddMedicationSheet({super.key, required this.onAdd});

  @override
  State<AddMedicationSheet> createState() => _AddMedicationSheetState();
}

class _AddMedicationSheetState extends State<AddMedicationSheet> {
  final DatabaseService _db = DatabaseService();
  final _formKey = GlobalKey<FormState>();

  String _name = '';
  String _brandName = '';
  double _dosage = 0;
  String _dosageUnit = 'mg';
  String _scheduledTime = '08:00';
  bool _alarmEnabled = false;
  
  List<Map<String, dynamic>> _drugSuggestions = [];
  bool _isLoading = false;

  final List<String> _units = ['mg', 'g', 'IU', 'mcg', '片', '粒', 'ml', '袋'];
  final List<String> _timePresets = ['08:00', '12:00', '18:00', '22:00'];

  @override
  void initState() {
    super.initState();
    _loadSuggestions();
  }

  Future<void> _loadSuggestions() async {
    final suggestions = await _db.searchDrugs('');
    setState(() {
      _drugSuggestions = suggestions;
    });
  }

  void _selectDrug(Map<String, dynamic> drug) {
    setState(() {
      _name = drug['name'] as String? ?? '';
      _brandName = drug['brand_name'] as String? ?? '';
      _dosage = (drug['common_dosage'] as num?)?.toDouble() ?? 0;
      _dosageUnit = drug['dosage_unit'] as String? ?? 'mg';
    });
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) return;
    _formKey.currentState!.save();

    if (_name.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('请选择或输入药物名称')),
      );
      return;
    }

    setState(() => _isLoading = true);

    try {
      final medication = Medication(
        name: _name,
        brandName: _brandName,
        dosage: _dosage,
        dosageUnit: _dosageUnit,
        scheduledTimes: [_scheduledTime],
        alarmEnabled: _alarmEnabled,
      );

      await _db.addMedication(medication);
      widget.onAdd();
    } finally {
      if (mounted) {
        setState(() => _isLoading = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: const BoxDecoration(
        color: AppTheme.surface,
        borderRadius: BorderRadius.vertical(top: Radius.circular(AppTheme.radiusXL)),
      ),
      child: DraggableScrollableSheet(
        initialChildSize: 0.9,
        minChildSize: 0.5,
        maxChildSize: 0.95,
        expand: false,
        builder: (context, scrollController) {
          return SingleChildScrollView(
            controller: scrollController,
            padding: const EdgeInsets.all(AppTheme.spacingL),
            child: Form(
              key: _formKey,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // 拖动指示器
                  Center(
                    child: Container(
                      width: 40,
                      height: 4,
                      decoration: BoxDecoration(
                        color: AppTheme.border,
                        borderRadius: BorderRadius.circular(2),
                      ),
                    ),
                  ),
                  const SizedBox(height: AppTheme.spacingL),

                  // 标题
                  Text('添加服药计划', style: AppTheme.titleLarge),
                  const SizedBox(height: AppTheme.spacingL),

                  // 药物选择
                  Text('选择药物', style: AppTheme.labelMedium),
                  const SizedBox(height: AppTheme.spacingS),
                  Wrap(
                    spacing: AppTheme.spacingS,
                    runSpacing: AppTheme.spacingS,
                    children: _drugSuggestions.take(8).map((drug) {
                      final name = drug['name'] as String? ?? '';
                      final brand = drug['brand_name'] as String? ?? '';
                      final isSelected = _name == name && _brandName == brand;
                      
                      return GestureDetector(
                        onTap: () => _selectDrug(drug),
                        child: Container(
                          padding: const EdgeInsets.symmetric(
                            horizontal: AppTheme.spacingM,
                            vertical: AppTheme.spacingS,
                          ),
                          decoration: BoxDecoration(
                            color: isSelected ? AppTheme.accent : AppTheme.surfaceVariant,
                            borderRadius: BorderRadius.circular(AppTheme.radiusRound),
                          ),
                          child: Text(
                            brand.isNotEmpty ? '$name·$brand' : name,
                            style: AppTheme.bodySmall.copyWith(
                              color: isSelected ? Colors.white : AppTheme.textSecondary,
                            ),
                          ),
                        ),
                      );
                    }).toList(),
                  ),

                  const SizedBox(height: AppTheme.spacingL),

                  // 自定义输入
                  Row(
                    children: [
                      Expanded(
                        flex: 2,
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text('药物名称', style: AppTheme.labelMedium),
                            const SizedBox(height: AppTheme.spacingS),
                            TextFormField(
                              initialValue: _name,
                              decoration: const InputDecoration(hintText: '如: 维生素D3'),
                              onChanged: (v) => setState(() => _name = v),
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(width: AppTheme.spacingM),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text('品牌', style: AppTheme.labelMedium),
                            const SizedBox(height: AppTheme.spacingS),
                            TextFormField(
                              initialValue: _brandName,
                              decoration: const InputDecoration(hintText: '可选'),
                              onChanged: (v) => setState(() => _brandName = v),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),

                  const SizedBox(height: AppTheme.spacingL),

                  // 剂量
                  Row(
                    children: [
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text('剂量', style: AppTheme.labelMedium),
                            const SizedBox(height: AppTheme.spacingS),
                            TextFormField(
                              initialValue: _dosage > 0 ? _dosage.toString() : '',
                              keyboardType: TextInputType.number,
                              decoration: const InputDecoration(hintText: '0'),
                              onChanged: (v) {
                                setState(() {
                                  _dosage = double.tryParse(v) ?? 0;
                                });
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
                            Text('单位', style: AppTheme.labelMedium),
                            const SizedBox(height: AppTheme.spacingS),
                            Container(
                              padding: const EdgeInsets.symmetric(horizontal: AppTheme.spacingM),
                              decoration: BoxDecoration(
                                color: AppTheme.surfaceVariant,
                                borderRadius: BorderRadius.circular(AppTheme.radiusM),
                              ),
                              child: DropdownButtonHideUnderline(
                                child: DropdownButton<String>(
                                  value: _dosageUnit,
                                  isExpanded: true,
                                  items: _units.map((u) => DropdownMenuItem(
                                    value: u,
                                    child: Text(u),
                                  )).toList(),
                                  onChanged: (v) {
                                    if (v != null) setState(() => _dosageUnit = v);
                                  },
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),

                  const SizedBox(height: AppTheme.spacingL),

                  // 服用时间
                  Text('服用时间', style: AppTheme.labelMedium),
                  const SizedBox(height: AppTheme.spacingS),
                  Row(
                    children: _timePresets.map((time) {
                      final isSelected = _scheduledTime == time;
                      return Expanded(
                        child: GestureDetector(
                          onTap: () => setState(() => _scheduledTime = time),
                          child: Container(
                            margin: EdgeInsets.only(
                              right: time != _timePresets.last ? AppTheme.spacingS : 0,
                            ),
                            padding: const EdgeInsets.symmetric(vertical: 12),
                            decoration: BoxDecoration(
                              color: isSelected ? AppTheme.accent : AppTheme.surfaceVariant,
                              borderRadius: BorderRadius.circular(AppTheme.radiusM),
                            ),
                            child: Center(
                              child: Text(
                                time,
                                style: AppTheme.bodySmall.copyWith(
                                  color: isSelected ? Colors.white : AppTheme.textSecondary,
                                ),
                              ),
                            ),
                          ),
                        ),
                      );
                    }).toList(),
                  ),

                  const SizedBox(height: AppTheme.spacingL),

                  // 闹钟提醒
                  Row(
                    children: [
                      Text('闹钟提醒', style: AppTheme.bodyMedium),
                      const Spacer(),
                      Switch(
                        value: _alarmEnabled,
                        onChanged: (v) => setState(() => _alarmEnabled = v),
                        activeColor: AppTheme.accent,
                      ),
                    ],
                  ),

                  const SizedBox(height: AppTheme.spacingXL),

                  // 提交按钮
                  SizedBox(
                    width: double.infinity,
                    child: ElevatedButton(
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
                          : const Text('添加'),
                    ),
                  ),

                  const SizedBox(height: AppTheme.spacingXL),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}
