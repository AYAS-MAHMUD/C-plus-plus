#include<stdio.h>

 int main(){
    struct student{
int SL ;
char first_name[20];
char last_name[20];
char address[20];
int  age;
float cgpa;

};

 
struct student s;

printf("Enter SL number : \n");
scanf("%d",&s.SL);
printf("Enter first name: \n");
scanf("%s",s.first_name);
printf("Enter last name: \n");
scanf("%s",s.last_name);
printf("Enter address: \n"); 
scanf("%s",s.address);
printf("Enter age: \n");
scanf("%d",&s.age);
printf("Enter cgpa : \n");
scanf("%f",&s.cgpa);
printf("\n");
printf(" SL number : %d \n First Name: %s\n Last name : %s\n Address   : %s \n Age       : %d \n CGPA      : %0.2f",s.SL,s.first_name,s.last_name,s.address,s.age,s.cgpa);
    return 0;
}


//  SL number : 223 
//  First Name: md
//  Last name : ayas
//  Address   : monkali 
//  Age       : 33
//  CGPA      : 3.440000