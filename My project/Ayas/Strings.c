#include<stdio.h>
int factorial(int n){
    int fact = 1;
    for(int i =2;i<=n;i++){
        fact*=i;
    }
    return fact;
}

int main(){
    int n;
    printf("Enter the value n:");
    scanf("%d",&n);

int a=factorial(n);
printf(a);


    return 0;
}