class Person {
  String name;
  int age;
  String gender;

  Person(this.name, this.age, this.gender);

  void display() {
    print('Name: $name, Age: $age, Gender: $gender');
  }
}

void main() {
  Person p = Person('Yuan', 19, 'Male');
  p.display();
}
