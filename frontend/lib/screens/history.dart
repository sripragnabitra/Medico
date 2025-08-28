import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

class HistoryScreen extends StatefulWidget {
  final String patientId;
  const HistoryScreen({super.key, required this.patientId});

  @override
  State<HistoryScreen> createState() => _HistoryScreenState();
}

class _HistoryScreenState extends State<HistoryScreen> {
  List<dynamic> history = [];
  bool _loading = true;

  @override
  void initState() {
    super.initState();
    fetchHistory();
  }

  Future<void> fetchHistory() async {
    final response = await http.get(
      Uri.parse("http://10.0.2.2:8000/history/${widget.patientId}"),
    );

    if (response.statusCode == 200) {
      setState(() {
        history = json.decode(response.body);
        _loading = false;
      });
    } else {
      setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Prescription History")),
      body: _loading
          ? const Center(child: CircularProgressIndicator())
          : history.isEmpty
              ? const Center(child: Text("No history found"))
              : ListView.builder(
                  itemCount: history.length,
                  itemBuilder: (context, index) {
                    final row = history[index];
                    return ListTile(
                      title: Text("Doctor: ${row[1]}"),
                      subtitle: Text(
                        "Diagnosis: ${row[2]}\nMedicine: ${row[3] ?? 'None'} ${row[4] ?? ''}",
                      ),
                      trailing: Text(row[0]), // date
                    );
                  },
                ),
    );
  }
}
