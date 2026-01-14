import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../services/database_service.dart';
import '../models/medication.dart';
import '../models/medication_record.dart';
import '../widgets/add_medication_sheet.dart';
import '../widgets/medication_list_sheet.dart';

/// 吃药! 主页面
class MedicationScreen extends StatefulWidget {
  const MedicationScreen({super.key});

  @override
  State<MedicationScreen> createState() => _MedicationScreenState();
}

class _MedicationScreenState extends State<MedicationScreen> {
  final DatabaseService _db = DatabaseService();
  
  List<Medication> _medications = [];
  List<MedicationBatch> _batches = [];
  Map<String, int> _status = {'total': 0, 'taken': 0, 'pending': 0};
  MedicationBatch? _nextBatch;
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadData();
  }

  Future<void> _loadData() async {
    setState(() => _isLoading = true);
    
    await _db.generateDailyRecords();
    
    final medications = await _db.getAllMedications();
    final batches = await _db.getTodayBatches();
    final status = await _db.getTodayStatus();
    final nextBatch = await _db.getNextBatch();
    
    setState(() {
      _medications = medications;
      _batches = batches;
      _status = status;
      _nextBatch = nextBatch;
      _isLoading = false;
    });
  }

  void _showAddMedication() {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => AddMedicationSheet(
        onAdd: () {
          Navigator.pop(context);
          _loadData();
        },
      ),
    );
  }

  void _showMedicationList() {
    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => MedicationListSheet(
        onChanged: () {
          _loadData();
        },
      ),
    );
  }

  Future<void> _takeMedication() async {
    if (_nextBatch != null) {
      await _db.markBatchTaken(_nextBatch!.time);
      _loadData();
      
      final newNextBatch = await _db.getNextBatch();
      if (newNextBatch != null) {
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text('已完成 ${_nextBatch!.time}，下次服药: ${newNextBatch.time}')),
          );
        }
      } else {
        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            const SnackBar(content: Text('今日服药已全部完成')),
          );
        }
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            _buildTopBar(),
            Expanded(
              child: _isLoading
                  ? const Center(
                      child: CircularProgressIndicator(
                        strokeWidth: 1.5,
                        color: AppTheme.textSecondary,
                      ),
                    )
                  : RefreshIndicator(
                      onRefresh: _loadData,
                      child: SingleChildScrollView(
                        physics: const AlwaysScrollableScrollPhysics(),
                        child: Column(
                          children: [
                            const SizedBox(height: AppTheme.spacingXL),
                            _buildCenterButton(),
                            const SizedBox(height: AppTheme.spacingXL),
                            if (_batches.isNotEmpty) _buildBatchList(),
                            const SizedBox(height: AppTheme.spacingXXL),
                          ],
                        ),
                      ),
                    ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildTopBar() {
    return Padding(
      padding: const EdgeInsets.symmetric(
        horizontal: AppTheme.spacingM,
        vertical: AppTheme.spacingS,
      ),
      child: Row(
        children: [
          // 左侧添加按钮
          _buildIconButton(Icons.add, _showAddMedication),
          
          const Spacer(),
          
          // 中间标题
          Text(
            '药不能停',
            style: AppTheme.titleMedium.copyWith(
              letterSpacing: 1,
            ),
          ),
          
          const Spacer(),
          
          // 右侧列表按钮
          _buildIconButton(Icons.list, _showMedicationList),
        ],
      ),
    );
  }

  Widget _buildIconButton(IconData icon, VoidCallback onTap) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        width: 40,
        height: 40,
        decoration: BoxDecoration(
          color: AppTheme.surfaceVariant,
          borderRadius: BorderRadius.circular(AppTheme.radiusM),
        ),
        child: Icon(
          icon,
          size: 20,
          color: AppTheme.textSecondary,
        ),
      ),
    );
  }

  Widget _buildCenterButton() {
    final hasMedications = _medications.isNotEmpty;
    final pending = _status['pending'] ?? 0;
    final total = _status['total'] ?? 0;
    
    // 状态判断
    String mainText;
    String subText;
    Color bgColor;
    IconData icon;
    VoidCallback? onTap;
    
    if (!hasMedications) {
      // 无服药计划
      mainText = '添加计划';
      subText = '点击左上角 + 添加';
      bgColor = AppTheme.surfaceVariant;
      icon = Icons.add;
      onTap = _showAddMedication;
    } else if (pending > 0) {
      // 有待服药
      mainText = '吃药!';
      subText = _nextBatch != null ? '${_nextBatch!.time} · $pending种待服' : '';
      bgColor = AppTheme.textPrimary;
      icon = Icons.medication;
      onTap = _takeMedication;
    } else {
      // 已完成
      mainText = '已完成';
      subText = '今日已服用$total种';
      bgColor = AppTheme.taken;
      icon = Icons.check;
      onTap = null;
    }
    
    return GestureDetector(
      onTap: onTap,
      child: Container(
        width: 200,
        height: 200,
        decoration: BoxDecoration(
          color: bgColor,
          shape: BoxShape.circle,
          boxShadow: hasMedications ? AppTheme.shadowLarge : null,
        ),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              icon,
              size: 48,
              color: hasMedications ? Colors.white : AppTheme.textTertiary,
            ),
            const SizedBox(height: AppTheme.spacingS),
            Text(
              mainText,
              style: AppTheme.titleLarge.copyWith(
                color: hasMedications ? Colors.white : AppTheme.textSecondary,
                fontWeight: FontWeight.w500,
              ),
            ),
            if (subText.isNotEmpty) ...[
              const SizedBox(height: 4),
              Text(
                subText,
                style: AppTheme.bodySmall.copyWith(
                  color: hasMedications 
                      ? Colors.white.withOpacity(0.8) 
                      : AppTheme.textTertiary,
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }

  Widget _buildBatchList() {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: AppTheme.spacingM),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            '今日批次',
            style: AppTheme.labelMedium,
          ),
          const SizedBox(height: AppTheme.spacingM),
          ..._batches.map((batch) => _buildBatchCard(batch)),
        ],
      ),
    );
  }

  Widget _buildBatchCard(MedicationBatch batch) {
    return Container(
      margin: const EdgeInsets.only(bottom: AppTheme.spacingS),
      padding: const EdgeInsets.all(AppTheme.spacingM),
      decoration: BoxDecoration(
        color: AppTheme.surface,
        borderRadius: BorderRadius.circular(AppTheme.radiusL),
        border: Border.all(color: AppTheme.border, width: 0.5),
      ),
      child: Row(
        children: [
          // 时间
          Container(
            padding: const EdgeInsets.symmetric(
              horizontal: AppTheme.spacingS,
              vertical: 4,
            ),
            decoration: BoxDecoration(
              color: batch.allTaken 
                  ? AppTheme.taken.withOpacity(0.1) 
                  : AppTheme.pending.withOpacity(0.1),
              borderRadius: BorderRadius.circular(AppTheme.radiusS),
            ),
            child: Text(
              batch.time,
              style: AppTheme.labelMedium.copyWith(
                color: batch.allTaken ? AppTheme.taken : AppTheme.pending,
              ),
            ),
          ),
          
          const SizedBox(width: AppTheme.spacingM),
          
          // 药物列表
          Expanded(
            child: Text(
              batch.records.map((r) => '${r.displayName} ${r.dosageDisplay}').join(' · '),
              style: AppTheme.bodySmall,
              maxLines: 2,
              overflow: TextOverflow.ellipsis,
            ),
          ),
          
          // 状态
          Icon(
            batch.allTaken ? Icons.check_circle : Icons.radio_button_unchecked,
            size: 20,
            color: batch.allTaken ? AppTheme.taken : AppTheme.textDisabled,
          ),
        ],
      ),
    );
  }
}
