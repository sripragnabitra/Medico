import 'dart:io';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';
import 'package:http/http.dart' as http;
import 'history.dart';

class UploadScreen extends StatefulWidget {
  final String patientId;
  const UploadScreen({super.key, required this.patientId});

  @override
  State<UploadScreen> createState() => _UploadScreenState();
}

class _UploadScreenState extends State<UploadScreen> {
  File? _image;
  bool _isLoading = false;

  Future<void> _pickImage() async {
    final picker = ImagePicker();
    final picked = await picker.pickImage(source: ImageSource.gallery);

    if (picked != null) {
      setState(() => _image = File(picked.path));
    }
  }

  Future<void> _uploadImage() async {
    if (_image == null) return;

    setState(() => _isLoading = true);

    var request = http.MultipartRequest(
      "POST",
      Uri.parse("http://10.0.2.2:8000/upload"), // change to your backend URL
    );
    request.fields["patient_id"] = widget.patientId;
    request.files.add(await http.MultipartFile.fromPath("file", _image!.path));

    final response = await request.send();
    setState(() => _isLoading = false);

    if (response.statusCode == 200) {
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (_) => HistoryScreen(patientId: widget.patientId),
        ),
      );
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text("Upload failed")),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Upload Prescription")),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            _image == null
                ? const Text("No image selected")
                : Image.file(_image!, height: 200),
            const SizedBox(height: 20),
            ElevatedButton(onPressed: _pickImage, child: const Text("Pick Image")),
            ElevatedButton(
                onPressed: _uploadImage, child: const Text("Upload & Process")),
            if (_isLoading) const CircularProgressIndicator(),
          ],
        ),
      ),
    );
  }
}
