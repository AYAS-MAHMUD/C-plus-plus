#include<stdio.h>

int main(){
int n,r;
printf("Enter the value of N :");
scanf("%d",&n);
printf("Enter the value of R :");
scanf("%d",&r);
int nfact=1;
int rfact=1;
int nrfact=1;
for(int i=2;i<=n;i++){
     nfact=nfact*i;
}
for(int i=2;i<=r;i++){
     rfact=rfact*i;
}
for(int i=2;i<=n-r;i++){
     nrfact=nrfact*i;
}
int ncr=nfact/(rfact*nrfact);
printf("  NCR = %d",ncr);
     return 0;
}

