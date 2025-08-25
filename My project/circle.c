#include<stdio.h>
int main(){
float radius,diameter,circumfrence,Area;
printf("Enter radius : ");
scanf("%f",&radius);

diameter=radius*radius;
circumfrence=2*3.1416*radius;
Area=3.1416*radius*radius;

printf("The area is : %f \n",Area);
printf("The diameter is : %f\n",diameter);
printf("The circumfrence is : %f",circumfrence);

return 0;

 }