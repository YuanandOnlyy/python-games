insert and delete

#include "node.h"
#include <iostream>

void printList(Node* node) {
    Node* current = node;

    while (current != nullptr) {
        if (current->next == nullptr) {
            std::cout << current->value;
        } else {
            std::cout << current->value << " -> ";
        }

        current = current->next;
    }
}

Node* addNode(Node* node, int value) {
    Node* newNode = new Node;
    newNode->value = value;
    node->next = newNode;

    return newNode;
}

void insertAtPos(Node* linkedList, int newValue, int pos) {
    Node* newNode = new Node;
    newNode->value = newValue;

    Node* current = linkedList;

    int i = 0;
    while (i < pos && current != nullptr) {
        current = current->next;
        i++;
    }

    if (current != nullptr) {
        Node* temp = current->next;
        current->next = newNode;
        newNode->next = temp;
    }
}

void deleteAtPos(Node* head, int pos) {
    Node* current = head;

    int i = 0;
    while (i < pos && current != nullptr) {
        current = current->next;
        i++;
    }

    if (current != nullptr) {
        Node* temp = current->next;
        current->next = temp->next;

        delete temp;
    }
}