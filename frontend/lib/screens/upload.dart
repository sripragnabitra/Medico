import 'dart:io';
import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';
import 'package:http/http.dart' as http;
import 'package:firebase_auth/firebase_auth.dart';
import 'dart:convert';

class UploadScreen extends StatefulWidget {
  final User user;
  UploadScreen({required this.user});

  @override
  _UploadScreenState createState() => _UploadScreenState();
}

class _UploadScreenState extends State<UploadScreen> {
  File? _image;
  final picker = ImagePicker();

  Future<void> _pickImage() async {
    final picked = await picker.pickImage(source: ImageSource.gallery);
    if (picked != null) {
      setState(() => _image = File(picked.path));
    }
  }

  Future<void> _uploadImage() async {
    if (_image == null) return;

    final request = http.MultipartRequest(
      "POST",
      Uri.parse("http://127.0.0.1:8000/upload?patient_id=${widget.user.uid}"),
    );
    request.files.add(await http.MultipartFile.fromPath("file", _image!.path));

    final response = await request.send();
    final respStr = await response.stream.bytesToString();
    print("Response: $respStr");
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Upload Prescription")),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            _image != null ? Image.file(_image!, height: 150) : Text("No image"),
            ElevatedButton(onPressed: _pickImage, child: Text("Pick Image")),
            ElevatedButton(onPressed: _uploadImage, child: Text("Upload")),
            ElevatedButton(
              child: Text("View History"),
              onPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => HistoryScreen(uid: widget.user.uid),
                  ),
                );
              },
            )
          ],
        ),
      ),
    );
  }
}
