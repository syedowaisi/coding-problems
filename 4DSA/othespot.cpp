#include <iostream>
#include<bits/stdc++.h>
using namespace std;

int precedence(char oper) {
    if (oper == '^') return 3;
    if (oper == '*' || oper == '/') return 2;
    if (oper == '+' || oper == '-') return 1;
    return -1;
}
string infixToPrefix(string infix) {
    reverse(infix.begin(), infix.end());

    for (int i = 0; i < infix.length(); i++) {
        if (infix[i] == '('){
            infix[i] = ')';
        }
        else if (infix[i] == ')'){
            infix[i] = '(';
        }
    }
    cout << "now infix expression: " << infix << endl;
    stack<char> st;
    string result;

    for (char c : infix) {
        if (isalnum(c)) {
            result += c;
        }
        else if (c == '(') {
            st.push(c);
        }
        else if (c == ')') {
            while (!st.empty() && st.top() != '(') {
                result += st.top();
                st.pop();
            }
            st.pop(); 
        }
        else { 
            while (!st.empty() && precedence(c) < precedence(st.top())) {
                result += st.top();
                st.pop();
            }
            st.push(c);
        }
        // cout<<"now the stack is:"<<st <<endl;
        cout<<"now the result is:"<<result<<endl<<endl;
    }

    while (!st.empty()) {
        result += st.top();
        st.pop();
    }

    reverse(result.begin(), result.end());
    return result;
}

int main() {
    string infix;
    cout << "Enter infix expression: ";
    cin >> infix;

    string prefix = infixToPrefix(infix);
    cout << "Prefix expression: " << prefix << endl;

    return 0;
}
