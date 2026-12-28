<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="840" alt="Nguyễn Võ Bảo Nguyên, software engineer, hướng tới AI full-stack">
</picture>

[English](README.md) | **Tiếng Việt**

## Giới thiệu

Mình là software engineer, thích tự tay làm trọn một sản phẩm: từ phần lõi, công cụ dòng lệnh cho tới ứng dụng người dùng mở lên. Mình đang hướng tới AI full-stack, để làm được cả model lẫn sản phẩm chạy quanh nó.

Hiện mình dành phần lớn thời gian cho hai dự án: Clonesome, công cụ đồng bộ Git ngang hàng viết bằng Rust, và wynn-brain, bộ skill giúp coding agent làm việc theo đúng kế hoạch. Song song, mình chạy thí nghiệm machine learning bằng Python.

Mình bắt đầu từ tiêu chí nghiệm thu, viết test trước khi viết code, và báo cáo cả những gì thất bại.

## Dự án

Các repo này hiện để private nên chưa có link.

<table>
  <tr>
    <td width="76" valign="top"><img src="assets/icon-clonesome.svg" width="48" alt=""></td>
    <td>
      <b>Clonesome</b><br>
      <code>Rust</code> <code>iroh</code> <code>redb</code> <code>GPUI</code><br><br>
      Đồng bộ repo Git trực tiếp giữa các máy của bạn và một nhóm nhỏ, không cần server trung tâm. Daemon và công cụ dòng lệnh lo việc đồng bộ, phân quyền thành viên và pull request trên Windows và macOS.<br><br>
      <b>Trạng thái:</b> đang làm ứng dụng desktop.
    </td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/icon-wynn-brain.svg" width="48" alt=""></td>
    <td>
      <b>wynn-brain</b><br>
      <code>Python</code> <code>Claude Code</code><br><br>
      Bộ skill cho agent, đi từ ý tưởng, qua nghiên cứu và thiết kế, tới bản build đã review. Có sẵn công cụ kiểm tra văn bản tiếng Anh và tiếng Việt.<br><br>
      <b>Trạng thái:</b> đang dùng cho các dự án của mình.
    </td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/icon-atsc.svg" width="48" alt=""></td>
    <td>
      <b>atsc-predictive-interface</b><br>
      <code>Python</code> <code>PyTorch</code> <code>SUMO</code><br><br>
      Nghiên cứu đèn giao thông thích ứng: các agent học tăng cường điều khiển nút giao trong mô phỏng. Dự án làm chung.<br><br>
      <b>Trạng thái:</b> đang nghiên cứu.
    </td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/icon-legal.svg" width="48" alt=""></td>
    <td>
      <b>legal-text-aid-vn</b><br>
      <code>RAG</code> <code>Vietnamese NLP</code><br><br>
      Nghiên cứu cách giúp mọi người hiểu văn bản pháp luật Việt Nam, có trích dẫn nguồn và kiểm tra tính nhất quán.<br><br>
      <b>Trạng thái:</b> đang thiết kế nghiên cứu, chưa có phần cài đặt.
    </td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/icon-dimred.svg" width="48" alt=""></td>
    <td>
      <b>dimensionality-reduction-benchmark</b><br>
      <code>Python</code> <code>UMAP</code> <code>t-SNE</code> <code>PaCMAP</code><br><br>
      Đo mức độ giữ cấu trúc cục bộ và toàn cục của từng phương pháp trên Fashion-MNIST và PBMC 3k.<br><br>
      <b>Trạng thái:</b> đã xong thí nghiệm chính.
    </td>
  </tr>
</table>

Code public cũ hơn, chủ yếu là Java và C#, nằm trong [danh sách repo của mình](https://github.com/kyro2606?tab=repositories), ví dụ [máy bán hàng tự động chạy trên console, viết bằng Java](https://github.com/kyro2606/momo-talent-2021-vending-machine).

## Hoạt động

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/streak-dark.svg">
  <img src="assets/streak-light.svg" width="390" alt="Chuỗi ngày contribution hiện tại, chuỗi dài nhất và tổng số contribution">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-weekly-dark.svg">
  <img src="assets/stats-weekly-light.svg" width="390" alt="Biểu đồ cột số contribution mỗi tuần trong 26 tuần gần nhất">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-changes-dark.svg">
  <img src="assets/stats-changes-light.svg" width="390" alt="Số dòng thêm và xoá mỗi tháng trong 6 tháng gần nhất">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-focus-dark.svg">
  <img src="assets/stats-focus-light.svg" width="390" alt="Số commit của từng dự án trong 90 ngày gần nhất">
</picture>

Một [workflow trong repo này](.github/workflows/stats.yml) vẽ lại các thẻ này mỗi ngày. Thẻ streak dùng [streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats). Số liệu tính cả phần làm trong repo private.

## Công nghệ

| Mảng | Công cụ |
|---|---|
| **Đang tập trung** | `Rust` `Python` |
| Hệ thống và desktop | `Rust` `iroh` `redb` `GPUI` `Git` |
| AI và nghiên cứu | `Python` `PyTorch` `SUMO` `UMAP` `Claude Code` |
| Dự án trước đây | `Java` `C#` `HTML` `CSS` `JavaScript` |

## Liên hệ

- GitHub: [@kyro2606](https://github.com/kyro2606)
- LinkedIn: [in/kyro2606](https://www.linkedin.com/in/kyro2606/)
- Email: [wynn.nguyen2606@gmail.com](mailto:wynn.nguyen2606@gmail.com)
