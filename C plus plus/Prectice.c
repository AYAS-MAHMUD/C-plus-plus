#include<stdio.h>
int main(){
//     int n;
//     printf("Enter the value n : ");
//     scanf("%d",&n);

// int arr[n];
// for(int j=0;j<=n-1;j++){
//     scanf("%d",&arr[j]);
// }
int a[8]={1,2,33,4,5,6,7,8};

int max=a[0];

int smax=a[0];

for(int i=0;i<=7;i++){
    if(a[i]>max){
        max=a[i];
    }
   
}
for(int j=0;j<=7;j++){
    if(a[j]>smax && a[j]!=max){
        smax=a[j];
    }
   
}
 printf("The maximum value is : %d",smax);
return 0;
}