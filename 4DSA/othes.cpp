#include<iostream>
// #include <stack>
// #include <algorithm>
#include<bits/stdc++.h>
using namespace std;
int priority(char oper){
        if(oper=='^')return 3;
        if(oper=='*' || oper=='/')return 2;
        if(oper=='+' || oper=='-')return 1;
        return -1;        
}
bool isOperator(char c) {
    return (!isalnum(c) && c != '(' && c != ')');
}

