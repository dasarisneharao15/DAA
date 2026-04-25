// insertion sort
#include<iostream>
using namespace std;

void insertionSort(int arr[], int n)
{
    int i, j, temp;

    for(i = 1; i < n; i++)
    {
        temp = arr[i];
        j = i - 1;

        while(j >= 0 && arr[j] > temp)
        {
            arr[j + 1] = arr[j];  // shift element
            j--;
        }

        arr[j + 1] = temp;  // place temp in correct position
    }
}

int main()
{
    int n;

    cout << "Enter number of elements: ";
    cin >> n;

    int arr[n];

    cout << "Enter elements:\n";
    for(int i = 0; i < n; i++)
    {
        cin >> arr[i];
    }

    insertionSort(arr, n);

    cout << "Sorted array:\n";
    for(int i = 0; i < n; i++)
    {
        cout << arr[i] << " ";
    }

    return 0;
}