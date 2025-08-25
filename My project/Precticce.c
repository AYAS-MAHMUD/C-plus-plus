#include<stdio.h>
int main(){
int cp,sp,amount;
printf("Enter cp : ");
scanf("%d",&cp);

printf("Enter sp : ");
scanf("%d",&sp);

if(sp>cp){
      amount=sp-cp;
      printf("profit is : %d",amount);
      }else if(cp>sp){
            amount=cp-sp;
            printf("loss is : %d",amount);

      }else{
            printf("No profit no loss");
      }


      return 0;
}











