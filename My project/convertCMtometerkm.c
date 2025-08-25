#include<stdio.h>
int main(){

float cm,meter,km;
printf("Enter centimeter : ");
scanf("%f",&cm);

meter=cm/100.0;
km=cm/100000.0;


printf("length is meter : %.2f\n",meter);
printf("length is kilometer : %.2f",km);


    return 0;
}