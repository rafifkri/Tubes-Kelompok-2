import tkinter as tk
from tkinter import ttk, messagebox
import difflib


class Produk:
    def __init__(self, kode, nama, harga, stok):
        self.kode = kode
        self.nama = nama
        self.harga = harga
        self.stok = stok

class Aplikasi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Aplikasi Belanja")
        self.geometry("750x580")

        self.dataUser = {
            "Pengguna": "masuk",
            "Admin": "login"
        }

        self.produk_list = []
        self._isi_produk()

        self.jumlah_pilih = {}
        self.keranjang = []
        self.transaksi = []

        self.riwayat_transaksi = []

        self.current_sort_column = None
        self.current_sort_reverse = False

        self.frame_login = tk.Frame(self, bg="white")
        self.frame_daftar_produk = tk.Frame(self, bg="white")
        self.frame_keranjang = tk.Frame(self, bg="white")
        self.frame_riwayat = tk.Frame(self, bg="white")

        self._build_login()
        self._build_daftar_produk()
        self._build_keranjang()
        self._build_riwayat()

        self.show_frame(self.frame_login)
        
    def open_kelola_barang(self):
        top = tk.Toplevel(self)
        top.title("Kelola Barang")
        top.geometry("450x350")  # Sesuaikan ukuran jendela untuk menampung kedua tombol

        # Tab untuk tambah produk
        self.add_product_frame(top)

        # Tab untuk hapus produk
        self.remove_product_frame(top)

    def add_product_frame(self, top):
        add_frame = tk.Frame(top)
        add_frame.pack(pady=10, padx=10, fill="both", expand=True)  # Pastikan frame tidak terpotong

        # Label dan entry untuk tambah produk
        tk.Label(add_frame, text="Tambah Produk", font=("Arial", 12)).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(add_frame, text="Kode:").grid(row=1, column=0)
        self.entry_kode = tk.Entry(add_frame)
        self.entry_kode.grid(row=1, column=1)

        tk.Label(add_frame, text="Nama Produk:").grid(row=2, column=0)
        self.entry_nama = tk.Entry(add_frame)
        self.entry_nama.grid(row=2, column=1)

        tk.Label(add_frame, text="Harga (Rp):").grid(row=3, column=0)
        self.entry_harga = tk.Entry(add_frame)
        self.entry_harga.grid(row=3, column=1)

        tk.Label(add_frame, text="Stok:").grid(row=4, column=0)
        self.entry_stok = tk.Entry(add_frame)
        self.entry_stok.grid(row=4, column=1)

        # Tombol untuk menambah produk
        btn_tambah = tk.Button(add_frame, text="Tambah Produk", command=self.tambah_produk)
        btn_tambah.grid(row=5, column=0, columnspan=2, pady=10)

    def remove_product_frame(self, top):
        remove_frame = tk.Frame(top)
        remove_frame.pack(pady=10, padx=10, fill="both", expand=True)  # Menambahkan lebih banyak ruang

        # Label dan entry untuk hapus produk
        tk.Label(remove_frame, text="Hapus Produk", font=("Arial", 12)).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(remove_frame, text="Kode Produk:").grid(row=1, column=0)
        self.entry_kode_hapus = tk.Entry(remove_frame)
        self.entry_kode_hapus.grid(row=1, column=1)

        # Tombol untuk menghapus produk
        btn_hapus = tk.Button(remove_frame, text="Hapus Produk", command=self.hapus_produk)
        btn_hapus.grid(row=2, column=0, columnspan=2, pady=10)  # Pastikan tombol "Hapus Produk" berada pada baris baru



    def tambah_produk(self):
        kode = self.entry_kode.get().strip()
        nama = self.entry_nama.get().strip()
        harga = self.entry_harga.get().strip()
        stok = self.entry_stok.get().strip()

        if not kode or not nama or not harga or not stok:
            messagebox.showerror("Error", "Semua kolom harus diisi")
            return
        
        try:
            harga = int(harga)
            stok = int(stok)
        except ValueError:
            messagebox.showerror("Error", "Harga dan Stok harus berupa angka")
            return

        # Menambah produk ke list produk
        produk_baru = Produk(kode, nama, harga, stok)
        self.produk_list.append(produk_baru)
        self.refresh_produk_list()

        messagebox.showinfo("Sukses", f"Produk {nama} berhasil ditambahkan!")

    def hapus_produk(self):
        kode = self.entry_kode_hapus.get().strip()

        if not kode:
            messagebox.showerror("Error", "Kode produk harus diisi")
            return

        produk = next((p for p in self.produk_list if p.kode == kode), None)
        if produk:
            self.produk_list.remove(produk)
            self.refresh_produk_list()
            messagebox.showinfo("Sukses", f"Produk dengan kode {kode} berhasil dihapus!")
        else:
            messagebox.showerror("Error", f"Produk dengan kode {kode} tidak ditemukan")

    def refresh_produk_list(self):
        for i in self.tree_produk.get_children():
            self.tree_produk.delete(i)
        for produk in self.produk_list:
            self.tree_produk.insert("", "end", iid=produk.kode, values=(
                produk.kode,
                produk.nama,
                f"{produk.harga:,}",
                produk.stok,
                0,  # Jumlah (default 0)
                "+", 
                "-"
            ))





    def _isi_produk(self):
        data = [
            ("P001", "Indomie Goreng", 3000, 100),
            ("P002", "Aqua Botol 600ml", 3500, 80),
            ("P003", "Tissue Paseo", 12000, 40),
            ("P004", "Sabun Lifebuoy", 4500, 60),
            ("P005", "Pepsodent 75gr", 7500, 50),
            ("P006", "Minyak Goreng 1L", 15000, 30),
            ("P007", "Gula Pasir 1kg", 13500, 25),
            ("P008", "Kopi Kapal Api", 2500, 100),
            ("P009", "Mie Sedap Soto", 2800, 90),
            ("P010", "Susu Dancow 400gr", 35000, 20),
            ("P011", "Beras Ramos 5kg", 60000, 15),
            ("P012", "Rinso Cair 800ml", 18000, 25),
            ("P013", "Baygon Spray", 22000, 12),
            ("P014", "Roti Sari Roti", 6500, 45),
            ("P015", "Telur Ayam 1kg", 27000, 20),
            ("P016", "Sunlight Jeruk 750ml", 14000, 35),
            ("P017", "Detergen Daia 1kg", 11500, 30),
            ("P018", "Teh Botol Sosro", 4000, 75),
            ("P019", "Chitato BBQ 68gr", 8500, 50),
            ("P020", "Sikat Gigi Formula", 7000, 60),
            ("P021", "Pensil 2B Faber", 2000, 120),
            ("P022", "Pulpen Biru Faster", 2500, 100),
            ("P023", "Buku Tulis Sidu", 3000, 200),
            ("P024", "Penghapus Staedtler", 1500, 80),
            ("P025", "Rautan Pensil Joyko", 1800, 60),
            ("P026", "Spidol Snowman", 7500, 50),
            ("P027", "Stabilo Hijau", 9500, 45),
            ("P028", "Penggaris 30cm", 4000, 70),
            ("P029", "Map Plastik", 2000, 90),
            ("P030", "Lakban Bening", 3500, 50),
            ("P031", "Stapler Kangaroo", 15000, 20),
            ("P032", "Isi Staples No.10", 2000, 100),
            ("P033", "Kertas HVS A4 70gr", 40000, 25),
            ("P034", "Amplop Putih Biasa", 500, 300),
            ("P035", "Kalkulator Casio", 75000, 10),
            ("P036", "Binder Notebook", 18000, 35),
            ("P037", "Tip-Ex Cair", 6000, 45),
            ("P038", "Paper Clip Jumbo", 2500, 150),
            ("P039", "Bulpen Gel Pilot", 11000, 40),
            ("P040", "Notes Tempel", 8500, 60),
            ("P041", "Cutter Besar", 12000, 20),
            ("P042", "Double Tape", 5000, 40),
            ("P043", "Spidol Putih", 9500, 30),
            ("P044", "Kertas Origami", 4000, 100),
            ("P045", "Jangka Logam", 15000, 15),
            ("P046", "Kompas Sekolah", 18000, 10),
            ("P047", "Penghapus Papan", 7000, 25),
            ("P048", "Klip Kertas", 2000, 200),
            ("P049", "Kertas Kado", 3000, 90),
            ("P050", "Tas Plastik Besar", 1500, 100),
        ]
        for kode, nama, harga, stok in data:
            self.produk_list.append(Produk(kode, nama, harga, stok))

    def show_frame(self, frame):
        # Sembunyikan semua frame
        for f in (self.frame_login, self.frame_daftar_produk, self.frame_keranjang, self.frame_riwayat):
            f.pack_forget()

        # Sebelum menampilkan frame, panggil fungsi refresh yang sesuai
        if frame is self.frame_daftar_produk:
            self.refresh_produk_list()
        elif frame is self.frame_keranjang:
            self.refresh_keranjang_list()
        elif frame is self.frame_riwayat:
            self.refresh_tree_riwayat()

        # Tampilkan frame yang diinginkan
        frame.pack(fill="both", expand=True)

    # ---- LOGIN ----
    def _build_login(self):
        frame = self.frame_login
        tk.Label(frame, text="Username:").pack(pady=5)
        self.entry_username = tk.Entry(frame)
        self.entry_username.pack()

        tk.Label(frame, text="Password:").pack(pady=5)
        self.entry_password = tk.Entry(frame, show="*")
        self.entry_password.pack()

        btn_login = tk.Button(frame, text="Login", command=self.login)
        btn_login.pack(pady=10)

    def login(self):
        username = self.entry_username.get()
        password = self.entry_password.get()
        if username == "Pengguna" and password == self.dataUser["Pengguna"]:
            messagebox.showinfo("Sukses", f"Selamat datang {username}")
            self.show_frame(self.frame_daftar_produk)
        elif username == "Admin" and password == self.dataUser["Admin"]:
            messagebox.showinfo("Sukses", f"Selamat datang {username}")
            messagebox.showinfo("Info", "Fitur admin belum tersedia")
        else:
            messagebox.showerror("Gagal", "Username atau password salah")

    # ---- DAFTAR PRODUK ----
    def _build_daftar_produk(self):
        frame = self.frame_daftar_produk
        tk.Label(frame, text="Daftar Produk", font=("Arial", 16), bg="white").pack(pady=10)

        # Add "Kelola Barang" button
        btn_kelola_barang = tk.Button(frame, text="Kelola Barang", command=self.open_kelola_barang)
        btn_kelola_barang.pack(pady=10)

        search_frame = tk.Frame(frame, bg="white")
        search_frame.pack(pady=5, fill="x")

        tk.Label(search_frame, text="Cari Produk (Kode/Nama):", bg="white").pack(side="left", padx=(5, 2))
        self.entry_search = tk.Entry(search_frame)
        self.entry_search.pack(side="left", padx=5, fill="x", expand=True)

        btn_search = tk.Button(search_frame, text="Cari", command=self.cari_produk)
        btn_search.pack(side="left", padx=5)

        btn_reset = tk.Button(search_frame, text="Reset", command=self.reset_cari_produk)
        btn_reset.pack(side="left")

        columns = ("kode", "nama", "harga", "stok", "jumlah", "plus", "minus")
        self.tree_produk = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        self.tree_produk.heading("kode", text="Kode", command=lambda: self.sort_column_click("kode"))
        self.tree_produk.heading("nama", text="Nama Produk", command=lambda: self.sort_column_click("nama"))
        self.tree_produk.heading("harga", text="Harga (Rp)", command=lambda: self.sort_column_click("harga"))
        self.tree_produk.heading("stok", text="Stok", command=lambda: self.sort_column_click("stok"))
        self.tree_produk.heading("jumlah", text="Jumlah")
        self.tree_produk.heading("plus", text="Tambahkan Barang")
        self.tree_produk.heading("minus", text="Kurangi Barang")

        self.tree_produk.column("kode", width=80, anchor="center")
        self.tree_produk.column("nama", width=220, anchor="w")
        self.tree_produk.column("harga", width=100, anchor="e")
        self.tree_produk.column("stok", width=60, anchor="center")
        self.tree_produk.column("jumlah", width=60, anchor="center")
        self.tree_produk.column("plus", width=80, anchor="center")
        self.tree_produk.column("minus", width=80, anchor="center")

        self.tree_produk.pack(padx=10, pady=5, fill="both", expand=True)
        self.tree_produk.bind("<ButtonRelease-1>", self.on_tree_click_jumlah)

        frame_btn = tk.Frame(frame, bg="white")
        frame_btn.pack(pady=10)

        btn_input_keranjang = tk.Button(frame_btn, text="Masukkan Semua ke Keranjang", command=self.masukkan_semua_ke_keranjang)
        btn_input_keranjang.grid(row=0, column=0, padx=10)

        btn_riwayat = tk.Button(frame_btn, text="Riwayat Transaksi", command=lambda: self.show_frame(self.frame_riwayat))
        btn_riwayat.grid(row=0, column=2, padx=10)

        btn_logout = tk.Button(frame_btn, text="Logout", command=self.logout)
        btn_logout.grid(row=0, column=3, padx=10)

        self.label_status_produk = tk.Label(frame, text="", fg="green", bg="white")
        self.label_status_produk.pack()

    def sort_column_click(self, kolom):
        if self.current_sort_column == kolom:
            self.current_sort_reverse = not self.current_sort_reverse
        else:
            self.current_sort_column = kolom
            self.current_sort_reverse = False

        if kolom == "nama":
            self.produk_list.sort(key=lambda p: p.nama.lower(), reverse=self.current_sort_reverse)
        elif kolom == "harga":
            self.produk_list.sort(key=lambda p: p.harga, reverse=self.current_sort_reverse)
        elif kolom == "kode":
            self.produk_list.sort(key=lambda p: p.kode.lower(), reverse=self.current_sort_reverse)
        elif kolom == "stok":
            self.produk_list.sort(key=lambda p: p.stok, reverse=self.current_sort_reverse)

        self.update_treeview_headers()
        self.refresh_produk_list()

    def update_treeview_headers(self):
        self.tree_produk.heading("kode", text="Kode", command=lambda: self.sort_column_click("kode"))
        self.tree_produk.heading("nama", text="Nama Produk", command=lambda: self.sort_column_click("nama"))
        self.tree_produk.heading("harga", text="Harga (Rp)", command=lambda: self.sort_column_click("harga"))
        self.tree_produk.heading("stok", text="Stok", command=lambda: self.sort_column_click("stok"))
        self.tree_produk.heading("plus", text="Tambahkan Barang")
        self.tree_produk.heading("minus", text="Kurangi Barang")

        if self.current_sort_column:
            arrow = " ▲" if not self.current_sort_reverse else " ▼"
            if self.current_sort_column == "kode":
                self.tree_produk.heading("kode", text="Kode" + arrow, command=lambda: self.sort_column_click("kode"))
            elif self.current_sort_column == "nama":
                self.tree_produk.heading("nama", text="Nama Produk" + arrow, command=lambda: self.sort_column_click("nama"))
            elif self.current_sort_column == "harga":
                self.tree_produk.heading("harga", text="Harga (Rp)" + arrow, command=lambda: self.sort_column_click("harga"))
            elif self.current_sort_column == "stok":
                self.tree_produk.heading("stok", text="Stok" + arrow, command=lambda: self.sort_column_click("stok"))

    def refresh_produk_list(self, data_filter=None):
        if data_filter is None:
            data_filter = self.produk_list
        for i in self.tree_produk.get_children():
            self.tree_produk.delete(i)
        for produk in data_filter:
            if produk.kode not in self.jumlah_pilih:
                self.jumlah_pilih[produk.kode] = 0
            harga_format = f"{produk.harga:,}"
            self.tree_produk.insert("", "end", iid=produk.kode, values=(
                produk.kode,
                produk.nama,
                harga_format,
                produk.stok,
                self.jumlah_pilih[produk.kode],
                "+",
                "-",
            ))

    def cari_produk(self):
        keyword = self.entry_search.get().strip().lower()
        if not keyword:
            messagebox.showinfo("Info", "Masukkan kata kunci untuk mencari produk")
            return

        # Cari exact match dulu
        hasil = [p for p in self.produk_list
                if keyword in p.nama.lower() or keyword in p.kode.lower()]

        if not hasil:
            # Ambil daftar nama produk lowercase
            daftar_nama = [p.nama.lower() for p in self.produk_list]
            # Cari suggestion terdekat (n=1, cutoff sensitifitas ~0.7)
            matches = difflib.get_close_matches(keyword, daftar_nama, n=1, cutoff=0.7)
            if matches:
                suggestion = matches[0]
                messagebox.showinfo(
                    "Info",
                    f"\"{keyword}\" tidak ditemukan, apakah maksud Anda \"{suggestion}\"?"
                )
                # Tampilkan hasil untuk suggestion
                hasil = [p for p in self.produk_list if p.nama.lower() == suggestion]
            else:
                messagebox.showinfo("Info", f"Produk \"{keyword}\" tidak ditemukan")
                return

    # Refresh Treeview dengan daftar hasil
        self.refresh_produk_list(hasil)


    def reset_cari_produk(self):
        self.entry_search.delete(0, tk.END)
        self.refresh_produk_list()

    def on_tree_click_jumlah(self, event):
        region = self.tree_produk.identify("region", event.x, event.y)
        if region != "cell":
            return
        col = self.tree_produk.identify_column(event.x)
        row_id = self.tree_produk.identify_row(event.y)
        if not row_id:
            return
        if col == "#6":  # "+"
            stok_tersedia = self.get_stok_produk(row_id)
            if self.jumlah_pilih[row_id] < stok_tersedia:
                self.jumlah_pilih[row_id] += 1
                self.update_jumlah_di_tree(row_id)
                # Kurangi stok langsung dan refresh agar terlihat di Treeview
                self.update_stok_produk(row_id, -1)
            else:
                messagebox.showinfo("Info", "Stok tidak cukup!")
        elif col == "#7":  # "-"
            if self.jumlah_pilih[row_id] > 0:
                self.jumlah_pilih[row_id] -= 1
                self.update_jumlah_di_tree(row_id)
                # Tambah stok kembali dan refresh agar terlihat di Treeview
                self.update_stok_produk(row_id, 1)

    def get_stok_produk(self, kode):
        produk = next((p for p in self.produk_list if p.kode == kode), None)
        return produk.stok if produk else 0

    def update_stok_produk(self, kode, jumlah):
        produk = next((p for p in self.produk_list if p.kode == kode), None)
        if produk:
            produk.stok += jumlah
            # Panggil refresh_produk_list agar Treeview otomatis menampilkan stok terbaru
            self.refresh_produk_list()

    def update_jumlah_di_tree(self, kode):
        vals = list(self.tree_produk.item(kode, "values"))
        vals[4] = self.jumlah_pilih[kode]
        self.tree_produk.item(kode, values=vals)

    def masukkan_semua_ke_keranjang(self):
        added_any = False
        for kode, jumlah in self.jumlah_pilih.items():
            if jumlah > 0:
                produk = next((p for p in self.produk_list if p.kode == kode), None)
                if produk:
                    for _ in range(jumlah):
                        self.keranjang.append(produk)
                    added_any = True
        if added_any:
            self.label_status_produk.config(text="Semua produk yang dipilih berhasil ditambahkan ke keranjang")
            self.label_status_produk.after(2000, lambda: self.label_status_produk.config(text=""))
            self.show_frame(self.frame_keranjang)
            for k in self.jumlah_pilih.keys():
                self.jumlah_pilih[k] = 0
        else:
            messagebox.showinfo("Info", "Belum ada produk yang dipilih untuk dimasukkan ke keranjang")

    def logout(self):
        self.keranjang.clear()
        self.transaksi.clear()
        self.jumlah_pilih.clear()
        self.entry_search.delete(0, tk.END)
        self.show_frame(self.frame_login)

    # ---- KERANJANG ----
    def _build_keranjang(self):
        frame = self.frame_keranjang
        tk.Label(frame, text="Keranjang Belanja", font=("Arial", 16), bg="white").pack(pady=10)

        self.listbox_keranjang = tk.Listbox(frame, width=70, height=15)
        self.listbox_keranjang.pack(padx=10, pady=5)

        self.label_total = tk.Label(frame, text="Total Harga: Rp0", font=("Arial", 12, "bold"), bg="white")
        self.label_total.pack()

        frame_btn = tk.Frame(frame, bg="white")
        frame_btn.pack(pady=10)

        btn_hitung = tk.Button(frame_btn, text="Hitung Total", command=self.hitung_total)
        btn_hitung.grid(row=0, column=0, padx=10)

        btn_transaksi = tk.Button(frame_btn, text="Masukkan ke Transaksi", command=self.transaksi_bayar)
        btn_transaksi.grid(row=0, column=1, padx=10)

        btn_kembali = tk.Button(frame_btn, text="Kembali ke Daftar Produk", command=lambda: self.show_frame(self.frame_daftar_produk))
        btn_kembali.grid(row=0, column=2, padx=10)

    def refresh_keranjang_list(self):
        self.listbox_keranjang.delete(0, tk.END)
        if not self.keranjang:
            return
        produk_count = {}
        for produk in self.keranjang:
            produk_count[produk.kode] = produk_count.get(produk.kode, 0) + 1
        for kode, jumlah in produk_count.items():
            produk = next((p for p in self.produk_list if p.kode == kode), None)
            if produk:
                self.listbox_keranjang.insert(tk.END, f"{produk.nama} x {jumlah} - Rp{produk.harga * jumlah:,}")

    def hitung_total(self):
        if not self.keranjang:
            messagebox.showinfo("Info", "Keranjang kosong")
            self.label_total.config(text="Total Harga: Rp0")
            return
        total = sum(p.harga for p in self.keranjang)

        diskon = 0
        if total >= 150000:
            diskon = 0.10
        elif total >= 50000:
            diskon = 0.05

        total_diskon = total * (1 - diskon)
        diskon_persen = int(diskon * 100)

        if diskon > 0:
            self.label_total.config(text=f"Total: Rp{total:,} - Diskon {diskon_persen}% → Bayar: Rp{int(total_diskon):,}")
        else:
            self.label_total.config(text=f"Total Harga: Rp{total:,}")

    def transaksi_bayar(self):
        if not self.keranjang:
            messagebox.showwarning("Peringatan", "Keranjang kosong, tidak bisa transaksi")
            return
        # Salin keranjang ke self.transaksi
        self.transaksi = list(self.keranjang)
        self.keranjang.clear()
        self.listbox_keranjang.delete(0, tk.END)
        self.label_total.config(text="Total Harga: Rp0")
        self.pilih_metode_bayar()

    def pilih_metode_bayar(self):
        top = tk.Toplevel(self)
        top.title("Metode Pembayaran")
        top.geometry("300x200")

        tk.Label(top, text="Pilih Metode Pembayaran").pack(pady=10)

        metode_var = tk.StringVar(value="Qris")
        metode_list = ["Qris", "Gopay", "Transfer", "Tunai"]
        for m in metode_list:
            tk.Radiobutton(top, text=m, variable=metode_var, value=m).pack(anchor='w')

        total = sum(p.harga for p in self.transaksi)

        diskon = 0
        if total >= 150000:
            diskon = 0.10
        elif total >= 50000:
            diskon = 0.05
        total_diskon = total * (1 - diskon)
        diskon_persen = int(diskon * 100)

        if diskon > 0:
            tk.Label(top, text=f"Total: Rp{total:,} - Diskon {diskon_persen}% → Bayar: Rp{int(total_diskon):,}", fg="green").pack()

        def konfirmasi():
            metode = metode_var.get()
            # Simpan transaksi ke riwayat sebelum dikosongkan
            entri = {
                "items": [(p.nama, self.transaksi.count(p), p.harga) for p in set(self.transaksi)],
                "total": total,
                "diskon": int(total * diskon),
                "bayar": int(total_diskon),
                "metode": metode
            }
            self.riwayat_transaksi.append(entri)

            messagebox.showinfo("Sukses", f"Pembayaran sebesar Rp{int(total_diskon):,} menggunakan {metode} berhasil!")
            self.tampilkan_struk(total, diskon, diskon_persen, total_diskon)
            self.transaksi.clear()
            top.destroy()
            self.show_frame(self.frame_daftar_produk)

        tk.Button(top, text="Konfirmasi", command=konfirmasi).pack(pady=15)

    def tampilkan_struk(self, total, diskon, diskon_persen, total_diskon):
        struk = "-------------------- Struk Pembayaran --------------------\n"
        for produk in self.transaksi:
            struk += f"{produk.nama} x 1 - Rp{produk.harga}\n"
        struk += "----------------------------------------------------------\n"
        struk += f"Total: Rp{total:,}\n"
        if diskon > 0:
            struk += f"Diskon {diskon_persen}%: -Rp{int(total * diskon)}\n"
        struk += f"Total Bayar: Rp{int(total_diskon):,}\n"
        struk += "----------------------------------------------------------\n"
        struk += "Terima kasih Sudah Belanja Di Nikomart!"

        messagebox.showinfo("Struk Pembayaran", struk)

    # ---- RIWAYAT TRANSAKSI ----
    def _build_riwayat(self):
        frame = self.frame_riwayat
        tk.Label(frame, text="Riwayat Transaksi", font=("Arial", 16), bg="white").pack(pady=10)

        columns = ("no", "tanggal", "items", "total", "diskon", "bayar", "metode")
        self.tree_riwayat = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        self.tree_riwayat.heading("no", text="No")
        self.tree_riwayat.heading("tanggal", text="Tanggal")
        self.tree_riwayat.heading("items", text="Daftar Item")
        self.tree_riwayat.heading("total", text="Total (Rp)")
        self.tree_riwayat.heading("diskon", text="Diskon (Rp)")
        self.tree_riwayat.heading("bayar", text="Bayar (Rp)")
        self.tree_riwayat.heading("metode", text="Metode")

        self.tree_riwayat.column("no", width=40, anchor="center")
        self.tree_riwayat.column("tanggal", width=120, anchor="center")
        self.tree_riwayat.column("items", width=200, anchor="w")
        self.tree_riwayat.column("total", width=80, anchor="e")
        self.tree_riwayat.column("diskon", width=80, anchor="e")
        self.tree_riwayat.column("bayar", width=80, anchor="e")
        self.tree_riwayat.column("metode", width=80, anchor="center")

        self.tree_riwayat.pack(padx=10, pady=5, fill="both", expand=True)

        frame_btn = tk.Frame(frame, bg="white")
        frame_btn.pack(pady=10)
        btn_kembali = tk.Button(frame_btn, text="Kembali ke Daftar Produk", command=lambda: self.show_frame(self.frame_daftar_produk))
        btn_kembali.pack()

    def refresh_tree_riwayat(self):
        # Bersihkan dulu isi treeview
        for i in self.tree_riwayat.get_children():
            self.tree_riwayat.delete(i)

        from datetime import datetime
        for idx, entri in enumerate(self.riwayat_transaksi, start=1):
            tanggal_str = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            daftar_item = ", ".join([f"{nama} x{qty}" for nama, qty, harga in entri["items"]])
            self.tree_riwayat.insert("", "end", values=(
                idx,
                tanggal_str,
                daftar_item,
                f"{entri['total']:,}",
                f"{entri['diskon']:,}",
                f"{entri['bayar']:,}",
                entri['metode']
            ))

if __name__ == "__main__":
    app = Aplikasi()
    app.mainloop()
