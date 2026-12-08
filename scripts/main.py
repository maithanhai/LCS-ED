

from scripts.gen_data import main as generate_data
from scripts.run_tests import main as run_tests
from scripts.benchmark import main as run_benchmark
from scripts.plot_figures import main as plot_figures

def main():
    print("1. Kiểm thử tính đúng")
    run_tests()

    print("2. Sinh dữ liệu thực nghiệm")
    generate_data()

    print("3. Đo thực nghiệm")
    run_benchmark()

    print("4. Vẽ đồ thị")
    plot_figures()

if __name__ == "__main__":
    main()