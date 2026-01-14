/// 用户模型

class User {
  final int? id;
  final String nickname;
  final String gender; // male, female, other
  final DateTime? birthDate;
  final double height; // cm
  final double weight; // kg
  final bool isOnboarded;
  final DateTime createdAt;
  final DateTime updatedAt;

  User({
    this.id,
    this.nickname = '',
    this.gender = '',
    this.birthDate,
    this.height = 0,
    this.weight = 0,
    this.isOnboarded = false,
    DateTime? createdAt,
    DateTime? updatedAt,
  })  : createdAt = createdAt ?? DateTime.now(),
        updatedAt = updatedAt ?? DateTime.now();

  /// 计算年龄
  int? get age {
    if (birthDate == null) return null;
    final now = DateTime.now();
    int age = now.year - birthDate!.year;
    if (now.month < birthDate!.month ||
        (now.month == birthDate!.month && now.day < birthDate!.day)) {
      age--;
    }
    return age;
  }

  /// 计算BMI
  double? get bmi {
    if (height <= 0 || weight <= 0) return null;
    final heightM = height / 100;
    return weight / (heightM * heightM);
  }

  /// 从数据库Map转换
  factory User.fromMap(Map<String, dynamic> map) {
    return User(
      id: map['id'] as int?,
      nickname: map['nickname'] as String? ?? '',
      gender: map['gender'] as String? ?? '',
      birthDate: map['birth_date'] != null
          ? DateTime.parse(map['birth_date'] as String)
          : null,
      height: (map['height'] as num?)?.toDouble() ?? 0,
      weight: (map['weight'] as num?)?.toDouble() ?? 0,
      isOnboarded: (map['is_onboarded'] as int?) == 1,
      createdAt: map['created_at'] != null
          ? DateTime.parse(map['created_at'] as String)
          : DateTime.now(),
      updatedAt: map['updated_at'] != null
          ? DateTime.parse(map['updated_at'] as String)
          : DateTime.now(),
    );
  }

  /// 转换为数据库Map
  Map<String, dynamic> toMap() {
    return {
      if (id != null) 'id': id,
      'nickname': nickname,
      'gender': gender,
      'birth_date': birthDate?.toIso8601String(),
      'height': height,
      'weight': weight,
      'is_onboarded': isOnboarded ? 1 : 0,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
    };
  }

  /// 复制并更新
  User copyWith({
    int? id,
    String? nickname,
    String? gender,
    DateTime? birthDate,
    double? height,
    double? weight,
    bool? isOnboarded,
  }) {
    return User(
      id: id ?? this.id,
      nickname: nickname ?? this.nickname,
      gender: gender ?? this.gender,
      birthDate: birthDate ?? this.birthDate,
      height: height ?? this.height,
      weight: weight ?? this.weight,
      isOnboarded: isOnboarded ?? this.isOnboarded,
      createdAt: createdAt,
      updatedAt: DateTime.now(),
    );
  }
}
