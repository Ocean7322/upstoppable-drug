import 'package:sqflite/sqflite.dart';
import 'package:path/path.dart';
import '../models/user.dart';
import '../models/medication.dart';
import '../models/medication_record.dart';

/// 数据库服务
class DatabaseService {
  static final DatabaseService _instance = DatabaseService._internal();
  factory DatabaseService() => _instance;
  DatabaseService._internal();

  Database? _database;

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDatabase();
    return _database!;
  }

  Future<Database> _initDatabase() async {
    final dbPath = await getDatabasesPath();
    final path = join(dbPath, 'unstoppable_drugs.db');

    return await openDatabase(
      path,
      version: 1,
      onCreate: _onCreate,
    );
  }

  Future<void> _onCreate(Database db, int version) async {
    // 用户表
    await db.execute('''
      CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nickname TEXT DEFAULT '',
        gender TEXT DEFAULT '',
        birth_date TEXT,
        height REAL DEFAULT 0,
        weight REAL DEFAULT 0,
        is_onboarded INTEGER DEFAULT 0,
        created_at TEXT,
        updated_at TEXT
      )
    ''');

    // 服药计划表
    await db.execute('''
      CREATE TABLE medications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        brand_name TEXT DEFAULT '',
        category TEXT DEFAULT 'medicine',
        dosage REAL DEFAULT 0,
        dosage_unit TEXT DEFAULT 'mg',
        frequency_per_day INTEGER DEFAULT 1,
        scheduled_times TEXT DEFAULT '08:00',
        alarm_enabled INTEGER DEFAULT 0,
        notes TEXT DEFAULT '',
        created_at TEXT,
        is_active INTEGER DEFAULT 1
      )
    ''');

    // 服药记录表
    await db.execute('''
      CREATE TABLE medication_records (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        medication_id INTEGER NOT NULL,
        record_date TEXT,
        scheduled_time TEXT DEFAULT '08:00',
        taken_time TEXT,
        is_taken INTEGER DEFAULT 0,
        notes TEXT DEFAULT '',
        created_at TEXT,
        FOREIGN KEY (medication_id) REFERENCES medications(id)
      )
    ''');

    // 药物库表（预置数据）
    await db.execute('''
      CREATE TABLE drug_library (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        brand_name TEXT DEFAULT '',
        category TEXT DEFAULT 'medicine',
        common_dosage REAL DEFAULT 0,
        dosage_unit TEXT DEFAULT 'mg',
        description TEXT DEFAULT '',
        usage_count INTEGER DEFAULT 0
      )
    ''');

    // 插入默认用户
    await db.insert('users', {
      'nickname': '',
      'is_onboarded': 0,
      'created_at': DateTime.now().toIso8601String(),
      'updated_at': DateTime.now().toIso8601String(),
    });

    // 插入预置药物
    await _insertDrugLibrary(db);
  }

  Future<void> _insertDrugLibrary(Database db) async {
    final drugs = [
      {'name': '维生素D3', 'brand_name': '星鲨', 'category': 'vitamin', 'common_dosage': 400, 'dosage_unit': 'IU'},
      {'name': '维生素D3', 'brand_name': 'Swisse', 'category': 'vitamin', 'common_dosage': 1000, 'dosage_unit': 'IU'},
      {'name': '维生素C', 'brand_name': '养生堂', 'category': 'vitamin', 'common_dosage': 500, 'dosage_unit': 'mg'},
      {'name': '维生素B族', 'brand_name': '汤臣倍健', 'category': 'vitamin', 'common_dosage': 1, 'dosage_unit': '片'},
      {'name': '钙片', 'brand_name': '钙尔奇', 'category': 'mineral', 'common_dosage': 600, 'dosage_unit': 'mg'},
      {'name': '鱼油', 'brand_name': '汤臣倍健', 'category': 'supplement', 'common_dosage': 1000, 'dosage_unit': 'mg'},
      {'name': '辅酶Q10', 'brand_name': '', 'category': 'supplement', 'common_dosage': 100, 'dosage_unit': 'mg'},
      {'name': '益生菌', 'brand_name': '合生元', 'category': 'supplement', 'common_dosage': 1, 'dosage_unit': '袋'},
      {'name': '褪黑素', 'brand_name': '', 'category': 'supplement', 'common_dosage': 3, 'dosage_unit': 'mg'},
      {'name': '阿司匹林', 'brand_name': '拜阿司匹灵', 'category': 'medicine', 'common_dosage': 100, 'dosage_unit': 'mg'},
      {'name': '二甲双胍', 'brand_name': '格华止', 'category': 'medicine', 'common_dosage': 500, 'dosage_unit': 'mg'},
      {'name': '阿托伐他汀', 'brand_name': '立普妥', 'category': 'medicine', 'common_dosage': 20, 'dosage_unit': 'mg'},
      {'name': '氨氯地平', 'brand_name': '络活喜', 'category': 'medicine', 'common_dosage': 5, 'dosage_unit': 'mg'},
      {'name': '奥美拉唑', 'brand_name': '洛赛克', 'category': 'medicine', 'common_dosage': 20, 'dosage_unit': 'mg'},
      {'name': '左甲状腺素钠', 'brand_name': '优甲乐', 'category': 'medicine', 'common_dosage': 50, 'dosage_unit': 'mcg'},
    ];

    for (final drug in drugs) {
      await db.insert('drug_library', drug);
    }
  }

  // ==================== 用户操作 ====================

  Future<User?> getUser() async {
    final db = await database;
    final result = await db.query('users', limit: 1);
    if (result.isEmpty) return null;
    return User.fromMap(result.first);
  }

  Future<void> updateUser(User user) async {
    final db = await database;
    await db.update(
      'users',
      user.toMap(),
      where: 'id = ?',
      whereArgs: [user.id],
    );
  }

  // ==================== 服药计划操作 ====================

  Future<int> addMedication(Medication medication) async {
    final db = await database;
    return await db.insert('medications', medication.toMap());
  }

  Future<List<Medication>> getAllMedications({bool activeOnly = true}) async {
    final db = await database;
    final result = await db.query(
      'medications',
      where: activeOnly ? 'is_active = 1' : null,
      orderBy: 'created_at DESC',
    );
    return result.map((e) => Medication.fromMap(e)).toList();
  }

  Future<void> updateMedication(Medication medication) async {
    final db = await database;
    await db.update(
      'medications',
      medication.toMap(),
      where: 'id = ?',
      whereArgs: [medication.id],
    );
  }

  Future<void> deleteMedication(int id) async {
    final db = await database;
    await db.update(
      'medications',
      {'is_active': 0},
      where: 'id = ?',
      whereArgs: [id],
    );
  }

  // ==================== 服药记录操作 ====================

  Future<void> generateDailyRecords() async {
    final db = await database;
    final today = DateTime.now().toIso8601String().split('T')[0];

    final medications = await getAllMedications();

    for (final med in medications) {
      for (final time in med.scheduledTimes) {
        // 检查是否已存在
        final existing = await db.query(
          'medication_records',
          where: 'medication_id = ? AND record_date = ? AND scheduled_time = ?',
          whereArgs: [med.id, today, time],
        );

        if (existing.isEmpty) {
          await db.insert('medication_records', {
            'medication_id': med.id,
            'record_date': today,
            'scheduled_time': time,
            'is_taken': 0,
            'created_at': DateTime.now().toIso8601String(),
          });
        }
      }
    }
  }

  Future<List<MedicationBatch>> getTodayBatches() async {
    final db = await database;
    final today = DateTime.now().toIso8601String().split('T')[0];

    // 获取今日所有记录（带药物信息）
    final result = await db.rawQuery('''
      SELECT 
        r.*, 
        m.name as medication_name,
        m.brand_name as medication_brand_name,
        m.dosage as medication_dosage,
        m.dosage_unit as medication_dosage_unit
      FROM medication_records r
      LEFT JOIN medications m ON r.medication_id = m.id
      WHERE r.record_date = ?
      ORDER BY r.scheduled_time
    ''', [today]);

    final records = result.map((e) => MedicationRecord.fromMap(e)).toList();

    // 按时间分组
    final Map<String, List<MedicationRecord>> groups = {};
    for (final record in records) {
      groups.putIfAbsent(record.scheduledTime, () => []).add(record);
    }

    // 转换为批次列表
    return groups.entries
        .map((e) => MedicationBatch(time: e.key, records: e.value))
        .toList()
      ..sort((a, b) => a.time.compareTo(b.time));
  }

  Future<MedicationBatch?> getNextBatch() async {
    final batches = await getTodayBatches();
    for (final batch in batches) {
      if (!batch.allTaken) return batch;
    }
    return null;
  }

  Future<void> markBatchTaken(String time) async {
    final db = await database;
    final today = DateTime.now().toIso8601String().split('T')[0];
    final now = DateTime.now().toIso8601String();

    await db.update(
      'medication_records',
      {'is_taken': 1, 'taken_time': now},
      where: 'record_date = ? AND scheduled_time = ? AND is_taken = 0',
      whereArgs: [today, time],
    );
  }

  Future<void> markAllTaken() async {
    final db = await database;
    final today = DateTime.now().toIso8601String().split('T')[0];
    final now = DateTime.now().toIso8601String();

    await db.update(
      'medication_records',
      {'is_taken': 1, 'taken_time': now},
      where: 'record_date = ? AND is_taken = 0',
      whereArgs: [today],
    );
  }

  Future<Map<String, int>> getTodayStatus() async {
    final db = await database;
    final today = DateTime.now().toIso8601String().split('T')[0];

    final result = await db.rawQuery('''
      SELECT 
        COUNT(*) as total,
        SUM(CASE WHEN is_taken = 1 THEN 1 ELSE 0 END) as taken
      FROM medication_records
      WHERE record_date = ?
    ''', [today]);

    final total = (result.first['total'] as int?) ?? 0;
    final taken = (result.first['taken'] as int?) ?? 0;

    return {
      'total': total,
      'taken': taken,
      'pending': total - taken,
    };
  }

  Future<Map<String, dynamic>> getStatistics(int days) async {
    final db = await database;
    final startDate = DateTime.now()
        .subtract(Duration(days: days))
        .toIso8601String()
        .split('T')[0];

    final result = await db.rawQuery('''
      SELECT 
        COUNT(*) as total,
        SUM(CASE WHEN is_taken = 1 THEN 1 ELSE 0 END) as taken
      FROM medication_records
      WHERE record_date >= ?
    ''', [startDate]);

    final total = (result.first['total'] as int?) ?? 0;
    final taken = (result.first['taken'] as int?) ?? 0;
    final rate = total > 0 ? (taken / total * 100) : 0.0;

    return {
      'total': total,
      'taken': taken,
      'missed': total - taken,
      'rate': rate.toStringAsFixed(1),
    };
  }

  // ==================== 药物库操作 ====================

  Future<List<Map<String, dynamic>>> searchDrugs(String keyword) async {
    final db = await database;
    if (keyword.isEmpty) {
      return await db.query(
        'drug_library',
        orderBy: 'usage_count DESC',
        limit: 20,
      );
    }
    return await db.query(
      'drug_library',
      where: 'name LIKE ? OR brand_name LIKE ?',
      whereArgs: ['%$keyword%', '%$keyword%'],
      orderBy: 'usage_count DESC',
      limit: 20,
    );
  }
}
