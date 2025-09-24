class HistoryScreen extends StatefulWidget {
  final String uid;
  HistoryScreen({required this.uid});

  @override
  _HistoryScreenState createState() => _HistoryScreenState();
}

class _HistoryScreenState extends State<HistoryScreen> {
  List prescriptions = [];

  Future<void> _fetchHistory() async {
    final response = await http.get(
      Uri.parse("http://127.0.0.1:8000/history/${widget.uid}"),
    );
    if (response.statusCode == 200) {
      setState(() {
        prescriptions = json.decode(response.body);
      });
    }
  }

  @override
  void initState() {
    super.initState();
    _fetchHistory();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("History")),
      body: ListView.builder(
        itemCount: prescriptions.length,
        itemBuilder: (ctx, i) {
          final p = prescriptions[i];
          return ListTile(
            title: Text(p["diagnosis"] ?? "Unknown Diagnosis"),
            subtitle: Text("Doctor: ${p["doctor"] ?? "N/A"}"),
          );
        },
      ),
    );
  }
}
