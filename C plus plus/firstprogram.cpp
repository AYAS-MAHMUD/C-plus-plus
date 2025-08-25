#include<iostream>
using namespace std;
int main(){
   int a[8]={1,2,3,4,5,6,7,8};
   int pair=0;
   int x=12;
   for(int i=0;i<=7;i++){
    for(int j=i+1;j<=7;j++){
        if(a[i]+a[j]==x){
            printf("(%d,%d)\n",a[i],a[j]);
            pair++;
        }
    }
   }
printf("The pair is : %d",pair);
}