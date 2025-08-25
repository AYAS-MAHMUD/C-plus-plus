#include<stdio.h>
int factorial(int x){
    int fact=1;
    for(int i=2;i<=x;i++){
        fact*=i;
    }
    return fact;
}
int conbination(int n,int r){
    int ncr = factorial(n)/(factorial(r)*factorial(n-r));
    return ncr;
}

int main(){
int n;
printf("Enter the value N : ");
scanf("%d",&n);/**/


for(int i=0;i<=n;i++){
    for(int j=0;j<=i;j++){
        int icj = conbination(i,j);
        printf("%d",icj);
    }
    printf("\n");
}


    return 0;
}