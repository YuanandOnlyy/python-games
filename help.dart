import 'dart:io';
void main(){
  print("hello ");
  String names="Yuan, PHilip, Cortez, Hi";

  List<String> listNames =names.split(",");

  print("number of ${listNames[1]}");
  print("Input text here: ");
  String name=stdin.readLineSync()!;

  print("hi ${name.length}${name.toUpperCase()}");  
  print("Input First Number: ");

  int? num1=int.parse(stdin.readLineSync()!);
  print("Input SEcond Number");
  int? num2=int.parse(stdin.readLineSync()!);

  int sum=num1 + num2;
  print("The sum is: $sum");




}