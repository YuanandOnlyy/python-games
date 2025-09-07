#include <iostream>
#include <queue>
#include <string>
#include <unordered_map>
#include <thread>
#include <chrono>
#include <mutex>
#include <atomic>

using namespace std;

struct Person {
    string name;
    int ticketNumber;
};

queue<Person> ticketQueue;
unordered_map<string, int> ticketMap; // Maps names to their ticket numbers
int ticketNumber = 1;
mutex queueMutex; // Mutex for thread synchronization
atomic<bool> running{true}; // Control variable for the dequeue thread

void clearInputBuffer() {
    cin.clear();
    cin.ignore(numeric_limits<streamsize>::max(), '\n');
}

void autoDequeue() {
    while (running) {
        this_thread::sleep_for(chrono::seconds(60)); // Wait for 60 seconds

        lock_guard<mutex> lock(queueMutex); // Lock the mutex to access the queue
        if (!ticketQueue.empty()) {
            Person person = ticketQueue.front();
            ticketQueue.pop();
            ticketMap.erase(person.name); // Remove from the map

            cout << "\nAfter 1 minute...\n";
            cout << "Dequeue: " << person.name << " received a ticket (Ticket #" << person.ticketNumber << ")\n";
            if (!ticketQueue.empty()) {
                cout << "Next in line: " << ticketQueue.front().name 
                     << " (Ticket #" << ticketQueue.front().ticketNumber << ")\n";
            }
            cout << "Queue size: " << ticketQueue.size() << endl;
        } else {
            cout << "\nAuto Dequeue: The queue is empty. No one to dequeue.\n";
        }
    }
}

int main() {
    int option;

    // Start the auto-dequeue thread
    thread dequeueThread(autoDequeue);

    do {
        cout << "\nWelcome to Olivia Rodrigo's Concert Ticketing System!\n";
        cout << "1. Enqueue a person\n";
        cout << "2. Check your position in the queue\n";
        cout << "3. Exit\n";
        cout << "Choose an option: ";

        cin >> option;
        clearInputBuffer();

        switch (option) {
            case 1: {
                string name;
                cout << "Enter the name: ";
                getline(cin, name);

                lock_guard<mutex> lock(queueMutex); // Lock the mutex to prevent concurrent access
                // Check for duplicate name
                if (ticketMap.find(name) != ticketMap.end()) {
                    cout << "Name already in queue!\n";
                } else {
                    ticketQueue.push({name, ticketNumber});
                    ticketMap[name] = ticketNumber++;
                    cout << name << " added to the queue with Ticket #" << ticketNumber - 1 << endl;
                    cout << "Queue size: " << ticketQueue.size() << endl;
                }
                break;
            }
            case 2: {
                string nameOrTicketNumber;
                cout << "Enter your name or ticket number: ";
                getline(cin, nameOrTicketNumber);

                lock_guard<mutex> lock(queueMutex); // Lock the mutex for safe access
                bool found = false;
                int position = 1;
                queue<Person> tempQueue = ticketQueue;

                while (!tempQueue.empty()) {
                    Person person = tempQueue.front();
                    tempQueue.pop();

                    if (person.name == nameOrTicketNumber || to_string(person.ticketNumber) == nameOrTicketNumber) {
                        found = true;
                        break;
                    }
                    position++;
                }

                if (found) {
                    cout << nameOrTicketNumber << " is currently at position " << position << " in the queue.\n";
                } else {
                    cout << "Name or ticket number not found in the queue.\n";
                }
                break;
            }
            case 3: {
                cout << "Exiting...\n";
                running = false; // Stop the dequeue thread
                dequeueThread.join(); // Wait for the thread to finish
                return 0;
            }
            default: {
                cout << "Invalid option. Please try again.\n";
            }
        }

    } while (option != 3);

    return 0;
}
