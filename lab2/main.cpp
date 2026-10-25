#include <iostream>
#include <fstream>
#include <vector>
#include <chrono>
#include <iomanip>
#include <omp.h>

using namespace std;
using namespace chrono;

int main() {
    int threads;
    cout << "Enter number of threads: ";
    cin >> threads;

    ifstream inA("A.txt");
    ifstream inB("B.txt");

    if (!inA.is_open() || !inB.is_open()) {
        cout << "Cannot open A.txt or B.txt" << endl;
        return 1;
    }

    int n;
    inA >> n;
    inB >> n;

    vector<vector<double>> mat1(n, vector<double>(n));
    vector<vector<double>> mat2(n, vector<double>(n));
    vector<vector<double>> res(n, vector<double>(n, 0.0));

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            inA >> mat1[i][j];

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            inB >> mat2[i][j];

    inA.close();
    inB.close();

    omp_set_num_threads(threads);

    auto t1 = high_resolution_clock::now();

#pragma omp parallel for
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            for (int k = 0; k < n; k++)
                res[i][j] += mat1[i][k] * mat2[k][j];

    auto t2 = high_resolution_clock::now();
    double tsec = duration_cast<microseconds>(t2 - t1).count() / 1e6;

    ofstream outC("C.txt");
    outC << n << endl;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++)
            outC << fixed << setprecision(15) << res[i][j] << " ";
        outC << endl;
    }
    outC.close();

    long long ops = 2LL * n * n * n;

    cout << "Size: " << n << "x" << n << endl;
    cout << "Threads: " << threads << endl;
    cout << "Operations: " << ops << endl;
    cout << "Time: " << tsec << " sec" << endl;
    cout << "GFLOPS: " << (ops / 1e9) / tsec << endl;

    cout << "Verification:" << endl;
    system("py verify.py");

    return 0;
}