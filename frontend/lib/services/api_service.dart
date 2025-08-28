import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;

class ApiService {
  static const String baseUrl = "http://10.0.2.2:8000"; // use localhost for emulator

  static Future<Map<String, dynamic>> uploadPrescription(String patientId, File image) async {
    var request = http.MultipartRequest("POST", Uri.parse("$baseUrl/upload?patient_id=$patientId"));
    request.files.add(await http.MultipartFile.fromPath("file", image.path));
    var response = await request.send();
    var responseData = await response.stream.bytesToString();
    return json.decode(responseData);
  }

  static Future<List<Map<String, dynamic>>> getHistory(String patientId) async {
    final response = await http.get(Uri.parse("$baseUrl/history/$patientId"));
    return List<Map<String, dynamic>>.from(json.decode(response.body));
  }
}
