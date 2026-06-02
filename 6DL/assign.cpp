#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;

int main() {
    int n, windowSize;

    cout << "Enter number of frames: ";
    cin >> n;

    cout << "Enter window size: ";
    cin >> windowSize;

    vector<bool> ack(n, false); 

    int base = 0;

    while (base < n) {
        cout << "\nSending frames: ";

        for (int i = base; i < base + windowSize && i < n; i++) {
            if (!ack[i]) {
                cout << i << " ";
            }
        }
        cout << endl;

        for (int i = base; i < base + windowSize && i < n; i++) {
            if (!ack[i]) {
                int success = rand() % 2; 
                if (success) {
                    cout << "Frame " << i << " received successfully.\n";
                    ack[i] = true;
                } else {
                    cout << "Frame " << i << " lost. Will retransmit.\n";
                }
            }
        }

        while (base < n && ack[base]) {
            base++;
        }
    }

    cout << "\nAll frames transmitted successfully.\n";

    return 0;
}