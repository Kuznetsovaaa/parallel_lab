#include <iostream>
#include <cuda_runtime.h>
#include <cstdlib>
#include <ctime>
#include <vector>

#define BLOCK_SIZE 32

__global__ void matrixMulKernel(float* A, float* B, float* C, int n) {
    int row = blockIdx.y * blockDim.y + threadIdx.y;
    int col = blockIdx.x * blockDim.x + threadIdx.x;
    if (row < n && col < n) {
        float sum = 0.0f;
        for (int i = 0; i < n; ++i) {
            sum += A[row * n + i] * B[i * n + col];
        }
        C[row * n + col] = sum;
    }
}

int main() {
    int sizes[] = {200, 400, 800, 1200, 1600, 2000};
    
    std::cout << "Размер\tВремя (ms)" << std::endl;
    std::cout << "------------------------" << std::endl;

    for (int s = 0; s < 6; ++s) {
        int n = sizes[s];
        size_t size = n * n * sizeof(float);

        float *h_A = (float*)malloc(size);
        float *h_B = (float*)malloc(size);
        
        for (int i = 0; i < n * n; ++i) {
            h_A[i] = (float)(rand() % 100) / 10.0f;
            h_B[i] = (float)(rand() % 100) / 10.0f;
        }

        float *d_A, *d_B, *d_C;
        cudaMalloc(&d_A, size);
        cudaMalloc(&d_B, size);
        cudaMalloc(&d_C, size);

        cudaMemcpy(d_A, h_A, size, cudaMemcpyHostToDevice);
        cudaMemcpy(d_B, h_B, size, cudaMemcpyHostToDevice);

        dim3 blockSize(BLOCK_SIZE, BLOCK_SIZE);
        dim3 gridSize((n + blockSize.x - 1) / blockSize.x, (n + blockSize.y - 1) / blockSize.y);

        matrixMulKernel<<<gridSize, blockSize>>>(d_A, d_B, d_C, n);
        cudaDeviceSynchronize();

        cudaEvent_t start, stop;
        cudaEventCreate(&start);
        cudaEventCreate(&stop);

        cudaEventRecord(start);
        matrixMulKernel<<<gridSize, blockSize>>>(d_A, d_B, d_C, n);
        cudaEventRecord(stop);
        cudaDeviceSynchronize();

        float milliseconds = 0;
        cudaEventElapsedTime(&milliseconds, start, stop);

        std::cout << n << "\t" << milliseconds << std::endl;

        free(h_A); free(h_B);
        cudaFree(d_A); cudaFree(d_B); cudaFree(d_C);
        cudaEventDestroy(start); cudaEventDestroy(stop);
    }

    return 0;
}
