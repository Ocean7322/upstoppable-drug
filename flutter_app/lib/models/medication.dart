/// 服药计划模型

class Medication {
  final int? id;
  final String name;
  final String brandName;
  final String category; // medicine, supplement, vitamin
  final double dosage;
  final String dosageUnit;
  final int frequencyPerDay;
  final List<String> scheduledTimes; // 如 ["08:00", "20:00"]
  final bool alarmEnabled;
  final String notes;
  final DateTime createdAt;
  final bool isActive;

  Medication({
    this.id,
    required this.name,
    this.brandName = '',
    this.category = 'medicine',
    this.dosage = 0,
    this.dosageUnit = 'mg',
    this.frequencyPerDay = 1,
    List<String>? scheduledTimes,
    this.alarmEnabled = false,
    this.notes = '',
    DateTime? createdAt,
    this.isActive = true,
  })  : scheduledTimes = scheduledTimes ?? ['08:00'],
        createdAt = createdAt ?? DateTime.now();

  /// 获取分类显示名称
  String get categoryDisplayName {
    switch (category) {
      case 'medicine':
        return '药物';
      case 'supplement':
        return '补剂';
      case 'vitamin':
        return '维生素';
      default:
        return '其他';
    }
  }

  /// 获取完整显示名称
  String get displayName {
    if (brandName.isNotEmpty) {
      return '$name · $brandName';
    }
    return name;
  }

  /// 获取剂量显示
  String get dosageDisplay {
    if (dosage <= 0) return '';
    // 处理整数显示
    if (dosage == dosage.roundToDouble()) {
      return '${dosage.toInt()}$dosageUnit';
    }
    return '$dosage$dosageUnit';
  }

  /// 从数据库Map转换
  factory Medication.fromMap(Map<String, dynamic> map) {
    final timesStr = map['scheduled_times'] as String? ?? '08:00';
    final times = timesStr.split(',').map((e) => e.trim()).toList();

    return Medication(
      id: map['id'] as int?,
      name: map['name'] as String? ?? '',
      brandName: map['brand_name'] as String? ?? '',
      category: map['category'] as String? ?? 'medicine',
      dosage: (map['dosage'] as num?)?.toDouble() ?? 0,
      dosageUnit: map['dosage_unit'] as String? ?? 'mg',
      frequencyPerDay: map['frequency_per_day'] as int? ?? 1,
      scheduledTimes: times,
      alarmEnabled: (map['alarm_enabled'] as int?) == 1,
      notes: map['notes'] as String? ?? '',
      createdAt: map['created_at'] != null
          ? DateTime.parse(map['created_at'] as String)
          : DateTime.now(),
      isActive: (map['is_active'] as int?) != 0,
    );
  }

  /// 转换为数据库Map
  Map<String, dynamic> toMap() {
    return {
      if (id != null) 'id': id,
      'name': name,
      'brand_name': brandName,
      'category': category,
      'dosage': dosage,
      'dosage_unit': dosageUnit,
      'frequency_per_day': frequencyPerDay,
      'scheduled_times': scheduledTimes.join(','),
      'alarm_enabled': alarmEnabled ? 1 : 0,
      'notes': notes,
      'created_at': createdAt.toIso8601String(),
      'is_active': isActive ? 1 : 0,
    };
  }

  /// 复制并更新
  Medication copyWith({
    int? id,
    String? name,
    String? brandName,
    String? category,
    double? dosage,
    String? dosageUnit,
    int? frequencyPerDay,
    List<String>? scheduledTimes,
    bool? alarmEnabled,
    String? notes,
    bool? isActive,
  }) {
    return Medication(
      id: id ?? this.id,
      name: name ?? this.name,
      brandName: brandName ?? this.brandName,
      category: category ?? this.category,
      dosage: dosage ?? this.dosage,
      dosageUnit: dosageUnit ?? this.dosageUnit,
      frequencyPerDay: frequencyPerDay ?? this.frequencyPerDay,
      scheduledTimes: scheduledTimes ?? this.scheduledTimes,
      alarmEnabled: alarmEnabled ?? this.alarmEnabled,
      notes: notes ?? this.notes,
      createdAt: createdAt,
      isActive: isActive ?? this.isActive,
    );
  }
}
