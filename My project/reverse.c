#include<stdio.h>
int main(){
// int a[5]={1,2,3,4,5};
// int b[5];
// for(int i=0;i<=4;i++){
//   b[i]=a[5-1-i];
// }
// for(int i=0;i<=4;i++){
// printf("%d ",b[i]);
// }
// int n;
// printf("a= ");
// scanf("%d",&n);

// int fact=1;
// for(int i=2;i<=n;i++){
//   fact*=i;
// }
// printf("%d",fact);
// int n;
// printf("Enter the value : ");
// scanf("%d",&n);
// for(int i=1;i<=n;i++){
//   for(int j=1;j<=n-i;j++){
//     printf(" ");
//   }
//   for(int k=1;k<=i;k++){
//       printf("* ");
//     }
//   printf("\n");
// }
int n;
printf("Enter n : ");
scanf("%d",&n);
for(int i=0;i<=n;i++){
  int first=1;
  for(int j=0;j<=i;j++){
    
    printf("%d",first);
    first=first*(i-j)/(j+1);
  }
  printf("\n");
}
  return 0;

}
