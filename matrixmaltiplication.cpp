#include<iostream>
using namespace std;
#define size 120
int main(){
    int matrix1[size][size],matrix2[size][size];
    int res[size][size];
    for(int i=0;i<size;i++){
        for(int j=0;j<size;j++){
            matrix1[i][j]=j-i;
            matrix2[i][j]=j-i;
        }
    }
    cout<<"Matrix1 is:"<<endl;
    for(int i=0;i<size;i++){
        for(int j=0;j<size;j++){
            cout<<matrix1[i][j]<<" ";
        }
        cout<<endl;
    }
    cout<<"Matrix2 is :"<<endl;
    for(int i=0;i<size;i++){
        for(int j=0;j<size;j++){
            cout<<matrix2[i][j]<<" ";
        }
        cout<<endl;
    }
    for(int i=0;i<size;i++){
        for(int j=0;j<size;j++){
            for(int k=0;k<size;k++){
                res[i][j]+=matrix1[i][k]*matrix2[k][j];
            }
        }
    }
    cout<<"Resulted Matrix multiplication is :"<<endl;
    for(int i=0;i<size;i++){
        for(int j=0;j<size;j++){
            cout<<res[i][j]<<" ";
        }
        cout<<endl;
    }
    return 0;
}