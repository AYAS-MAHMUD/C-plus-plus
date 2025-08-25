#include<stdio.h>
int all(int a,int b,int *sum,int *sub,int *mul,int *dev){
*sum=a+b;
*sub=a-b;
*mul=a*b;
*dev=a/b;
}
int main(){
int a,b;
printf("enter the value a : ");
scanf("%d",&a);
printf("enter the value b : ");
scanf("%d",&b);
int sum,sub,mul,dev;
all(a,b,&sum,&sub,&mul,&dev);
printf("sum=%d ,sub=%d ,mul=%d ,dev=%d ", sum,sub, mul,dev);
    return 0;
}