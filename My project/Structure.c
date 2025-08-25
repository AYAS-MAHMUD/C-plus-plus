// #include<stdio.h>

// struct address{
//     char city[20];
//     int pin;
//     char phone[14];
// };
// struct employee{
//     char name[20];
//     struct address add;

// };
// void main(){
//     struct employee emp;
//     printf("Enter employee information?\n");
//     scanf("%s %s %d %s",emp.name,emp.add.city,&emp.add.pin,emp.add.phone);
//     printf("Printing the employee information.....\n");
//     printf("name : %s\nCity : %s\nPincode : %d\nPhone : %s",emp.name,emp.add.city,emp.add.pin,emp.add.phone);
// }
// void main(){
//     char names[2][10],dummy;
//             int roll_numbers[2],i;
// float marks[2];
//     for(i=0;i<3;i++){
//         printf("Enter the name, roll number , and marks of the student :  %d",i+1);
//             scanf("%s %d %f",&names[i],&roll_numbers[i],&marks[i]);
//                 scanf("%c",&dummy);

//         }

//         printf("Printing the student details....\n");
//             for(i=0;i<3;i++){
//                     printf("%s %d %f\n",names[i],roll_numbers[i],marks[i]);

//                         }
// }
#include<stdio.h>



int main(){
   int n;
   printf("enter the value of n : ");
   scanf("%d",&n);
   int r;
    printf("enter the value of n : ");
   scanf("%d",&r);
   
   
   int nfact=1,rfact=1,nrfact=1;

   for(int i=0;i<=n;i++){
   nfact*=i;
   }
   for(int i=0;i<=r;i++){
   rfact*=i;
   }
   for(int i=0;i<=n-r;i++){
   nrfact*=i;
   }

   int factorial = nfact/(rfact*nrfact);

   printf("%d",factorial);
  
    return 0;
}