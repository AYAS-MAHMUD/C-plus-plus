#include<stdio.h>

int main (){
 struct book{
char name[20];
float price;
int page_number;

 }a;
a.price=34.54;




 printf("Enter your book : ");
 scanf("%c",a.name);
printf("price is : %f\n",a.price);
printf("book name is : %s",a.name);
    return 0;
}
