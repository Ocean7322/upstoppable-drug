import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../services/database_service.dart';
import '../models/medication.dart';

/// 服药计划列表底部弹窗
class MedicationListSheet extends StatefulWidget {
  final VoidCallback onChanged;

  const MedicationListSheet({super.key, required this.onChanged});

  @override
  State<MedicationListSheet> createState() => _MedicationListSheetState();
}

class _MedicationListSheetState extends State<MedicationListSheet> {
  final DatabaseService _db = DatabaseService();
  List<Medication> _medications = [];
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadData();
  }

  Future<void> _loadData() async {
    final medications = await _db.getAllMedications();
    setState(() {
      _medications = medications;
      _isLoading = false;
    });
  }

  Future<void> _deleteMedication(int id) async {
    await _db.deleteMedication(id);
    _loadData();
    widget.onChanged();
  }

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: const BoxDecoration(
        color: AppTheme.surface,
        borderRadius: BorderRadius.vertical(top: Radius.circular(AppTheme.radiusXL)),
      ),
      child: DraggableScrollableSheet(
        initialChildSize: 0.7,
        minChildSize: 0.4,
        maxChildSize: 0.9,
        expand: false,
        builder: (context, scrollController) {
          return Column(
            children: [
              // 拖动指示器和标题
              Padding(
                padding: const EdgeInsets.all(AppTheme.spacingL),
                child: Column(
                  children: [
                    Container(
                      width: 40,
                      height: 4,
                      decoration: BoxDecoration(
                        color: AppTheme.border,
                        borderRadius: BorderRadius.circular(2),
                      ),
                    ),
                    const SizedBox(height: AppTheme.spacingL),
                    Row(
                      children: [
                        Text('服药计划', style: AppTheme.titleLarge),
                        const Spacer(),
                        Text(
                          '${_medications.length}种',
                          style: AppTheme.bodySmall,
                        ),
                      ],
                    ),
                  ],
                ),
              ),
              
              const Divider(height: 1),
              
              // 列表
              Expanded(
                child: _isLoading
                    ? const Center(
                        child: CircularProgressIndicator(
                          strokeWidth: 1.5,
                          color: AppTheme.textSecondary,
                        ),
                      )
                    : _medications.isEmpty
                        ? Center(
                            child: Text(
                              '暂无服药计划',
                              style: AppTheme.bodyMedium,
                            ),
                          )
                        : ListView.separated(
                            controller: scrollController,
                            padding: const EdgeInsets.all(AppTheme.spacingM),
                            itemCount: _medications.length,
                            separatorBuilder: (_, __) => const SizedBox(height: AppTheme.spacingS),
                            itemBuilder: (context, index) {
                              final med = _medications[index];
                              return _buildMedicationCard(med);
                            },
                          ),
              ),
            ],
          );
        },
      ),
    );
  }

  Widget _buildMedicationCard(Medication med) {
    return Container(
      padding: const EdgeInsets.all(AppTheme.spacingM),
      decoration: BoxDecoration(
        color: AppTheme.background,
        borderRadius: BorderRadius.circular(AppTheme.radiusL),
        border: Border.all(color: AppTheme.border, width: 0.5),
      ),
      child: Row(
        children: [
          // 信息
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  med.displayName,
                  style: AppTheme.titleMedium,
                ),
                const SizedBox(height: 4),
                Text(
                  '${med.dosageDisplay} · ${med.scheduledTimes.join(", ")}',
                  style: AppTheme.bodySmall,
                ),
                if (med.alarmEnabled) ...[
                  const SizedBox(height: 4),
                  Row(
                    children: [
                      Icon(
                        Icons.alarm,
                        size: 12,
                        color: AppTheme.textTertiary,
                      ),
                      const SizedBox(width: 4),
                      Text(
                        '已开启提醒',
                        style: AppTheme.bodySmall.copyWith(
                          color: AppTheme.textTertiary,
                        ),
                      ),
                    ],
                  ),
                ],
              ],
            ),
          ),
          
          // 删除按钮
          GestureDetector(
            onTap: () => _showDeleteConfirm(med),
            child: Container(
              padding: const EdgeInsets.all(AppTheme.spacingS),
              child: Icon(
                Icons.close,
                size: 18,
                color: AppTheme.textTertiary,
              ),
            ),
          ),
        ],
      ),
    );
  }

  void _showDeleteConfirm(Medication med) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('删除确认'),
        content: Text('确定要删除「${med.displayName}」吗？'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('取消'),
          ),
          TextButton(
            onPressed: () {
              Navigator.pop(context);
              if (med.id != null) {
                _deleteMedication(med.id!);
              }
            },
            child: Text(
              '删除',
              style: TextStyle(color: AppTheme.error),
            ),
          ),
        ],
      ),
    );
  }
}
