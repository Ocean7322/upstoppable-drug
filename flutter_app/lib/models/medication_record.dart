/// 服药记录模型

class MedicationRecord {
  final int? id;
  final int medicationId;
  final DateTime recordDate;
  final String scheduledTime; // 如 "08:00"
  final DateTime? takenTime;
  final bool isTaken;
  final String notes;
  final DateTime createdAt;

  // 关联的药物信息（非数据库字段，用于显示）
  final String? medicationName;
  final String? medicationBrandName;
  final double? medicationDosage;
  final String? medicationDosageUnit;

  MedicationRecord({
    this.id,
    required this.medicationId,
    DateTime? recordDate,
    this.scheduledTime = '08:00',
    this.takenTime,
    this.isTaken = false,
    this.notes = '',
    DateTime? createdAt,
    this.medicationName,
    this.medicationBrandName,
    this.medicationDosage,
    this.medicationDosageUnit,
  })  : recordDate = recordDate ?? DateTime.now(),
        createdAt = createdAt ?? DateTime.now();

  /// 获取剂量显示
  String get dosageDisplay {
    if (medicationDosage == null || medicationDosage! <= 0) return '';
    final unit = medicationDosageUnit ?? 'mg';
    if (medicationDosage == medicationDosage!.roundToDouble()) {
      return '${medicationDosage!.toInt()}$unit';
    }
    return '$medicationDosage$unit';
  }

  /// 获取显示名称
  String get displayName {
    if (medicationBrandName != null && medicationBrandName!.isNotEmpty) {
      return '${medicationName ?? ''} · $medicationBrandName';
    }
    return medicationName ?? '';
  }

  /// 从数据库Map转换
  factory MedicationRecord.fromMap(Map<String, dynamic> map) {
    return MedicationRecord(
      id: map['id'] as int?,
      medicationId: map['medication_id'] as int? ?? 0,
      recordDate: map['record_date'] != null
          ? DateTime.parse(map['record_date'] as String)
          : DateTime.now(),
      scheduledTime: map['scheduled_time'] as String? ?? '08:00',
      takenTime: map['taken_time'] != null
          ? DateTime.parse(map['taken_time'] as String)
          : null,
      isTaken: (map['is_taken'] as int?) == 1,
      notes: map['notes'] as String? ?? '',
      createdAt: map['created_at'] != null
          ? DateTime.parse(map['created_at'] as String)
          : DateTime.now(),
      // 关联字段
      medicationName: map['medication_name'] as String?,
      medicationBrandName: map['medication_brand_name'] as String?,
      medicationDosage: (map['medication_dosage'] as num?)?.toDouble(),
      medicationDosageUnit: map['medication_dosage_unit'] as String?,
    );
  }

  /// 转换为数据库Map
  Map<String, dynamic> toMap() {
    return {
      if (id != null) 'id': id,
      'medication_id': medicationId,
      'record_date': recordDate.toIso8601String().split('T')[0],
      'scheduled_time': scheduledTime,
      'taken_time': takenTime?.toIso8601String(),
      'is_taken': isTaken ? 1 : 0,
      'notes': notes,
      'created_at': createdAt.toIso8601String(),
    };
  }

  /// 复制并更新
  MedicationRecord copyWith({
    int? id,
    int? medicationId,
    DateTime? recordDate,
    String? scheduledTime,
    DateTime? takenTime,
    bool? isTaken,
    String? notes,
  }) {
    return MedicationRecord(
      id: id ?? this.id,
      medicationId: medicationId ?? this.medicationId,
      recordDate: recordDate ?? this.recordDate,
      scheduledTime: scheduledTime ?? this.scheduledTime,
      takenTime: takenTime ?? this.takenTime,
      isTaken: isTaken ?? this.isTaken,
      notes: notes ?? this.notes,
      createdAt: createdAt,
      medicationName: medicationName,
      medicationBrandName: medicationBrandName,
      medicationDosage: medicationDosage,
      medicationDosageUnit: medicationDosageUnit,
    );
  }
}

/// 服药批次（按时间分组）
class MedicationBatch {
  final String time;
  final List<MedicationRecord> records;
  final bool allTaken;

  MedicationBatch({
    required this.time,
    required this.records,
  }) : allTaken = records.isNotEmpty && records.every((r) => r.isTaken);

  int get totalCount => records.length;
  int get takenCount => records.where((r) => r.isTaken).length;
  int get pendingCount => totalCount - takenCount;
}
