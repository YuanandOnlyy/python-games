#include <iostream>
#include <queue>
#include <string>
#include <unordered_map>
#include <chrono>
#include <thread>

using namespace std;

class Person {
public:
    string name;
    int ticket_number;

    Person(const string& name, int ticket_number)
        : name(name), ticket_number(ticket_number) {}
};

class TicketQueue {
private:
    queue<Person> peopleQueue;
    unordered_map<int, int> ticket_positions;
    int ticket_counter = 1;

public:
    void enqueue(const string& name) {
        Person person(name, ticket_counter);
        peopleQueue.push(person);
        ticket_positions[ticket_counter] = peopleQueue.size();
        cout << name << " added to the queue with Ticket #" << ticket_counter << "\n";
        ticket_counter++;
        displayQueueSize();
    }

    void dequeue() {
        if (!peopleQueue.empty()) {
            Person frontPerson = peopleQueue.front();
            cout << "Dequeue: " << frontPerson.name << " received a ticket (Ticket #"
                 << frontPerson.ticket_number << ")\n";
            peopleQueue.pop();
            updatePositions();
            displayQueueSize();
            peek();
        } else {
            cout << "Queue is empty, no one to dequeue.\n";
        }
    }

    bool isEmpty() const {
        return peopleQueue.empty();
    }

    void displayQueueSize() const {
        cout << "Queue size: " << peopleQueue.size() << "\n";
    }

    void peek() const {
        if (!peopleQueue.empty()) {
            Person frontPerson = peopleQueue.front();
            cout << "Next in line: " << frontPerson.name << " (Ticket #"
                 << frontPerson.ticket_number << ")\n";
        } else {
            cout << "No one is in line.\n";
        }
    }

    void position(const string& nameOrTicket) const {
        int ticket_number;
        try {
            ticket_number = stoi(nameOrTicket);
        } catch (...) {
            ticket_number = -1;
        }
        
        if (ticket_number != -1 && ticket_positions.count(ticket_number)) {
            cout << nameOrTicket << " is currently at position " << ticket_positions.at(ticket_number) << " in the queue.\n";
        } else {
            cout << nameOrTicket << " not found in the queue.\n";
        }
    }

private:
    void updatePositions() {
        int pos = 1;
        queue<Person> tempQueue = peopleQueue;
        ticket_positions.clear();
        while (!tempQueue.empty()) {
            Person person = tempQueue.front();
            ticket_positions[person.ticket_number] = pos++;
            tempQueue.pop();
        }
    }
};

void displayMenu() {
    cout << "\nWelcome to Olivia Rodrigo's Concert Ticketing System!\n";
    cout << "1. Enqueue a person\n";
    cout << "2. Check your position in the queue\n";
    cout << "3. Exit\n";
    cout << "Note: Dequeue will happen automatically every 5 seconds.\n";  // Updated for clarity
    cout << "Choose an option: ";
}

int main() {
    TicketQueue concertQueue;
    int choice;
    bool running = true;
    int elapsedSeconds = 0;

    while (running) {
        // Automatically dequeue every 5 seconds
        if (elapsedSeconds > 0 && elapsedSeconds % 5 == 0) {  
            cout << "\n--- Automatic Dequeue ---\n";
            concertQueue.dequeue();
        }

        displayMenu();
        cin >> choice;

        switch (choice) {
            case 1: {
                string name;
                cout << "Enter the name: ";
                cin >> name;
                concertQueue.enqueue(name);
                break;
            }
            case 2: {
                string nameOrTicket;
                cout << "Enter your name or ticket number: ";
                cin >> nameOrTicket;
                concertQueue.position(nameOrTicket);
                break;
            }
            case 3:
                running = false;
                cout << "Exiting...\n";
                break;
            default:
                cout << "Invalid option. Please try again.\n";
        }

        // Simulate 1-second delay
        this_thread::sleep_for(chrono::seconds(1));
        elapsedSeconds++;
    }

    return 0;
}
