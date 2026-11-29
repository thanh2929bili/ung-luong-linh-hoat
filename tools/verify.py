import json, collections, datetime as dt, pathlib
DB = json.load(open(pathlib.Path(__file__).resolve().parent.parent / 'data' / 'du_lieu_ung_luong.json', encoding='utf-8'))
nv = {r['ma_nv']: r for r in DB['nhan_vien']}
dn = {r['ma_dn']: r for r in DB['doanh_nghiep']}
ku = DB['khoan_ung']; cc = {r['ma_nv']: r for r in DB['cham_cong']}
errs = []
def chk(c, msg):
    if not c: errs.append(msg)
# khóa ngoại
for r in DB['nhan_vien']: chk(r['ma_dn'] in dn, ('fk nv', r['ma_nv']))
for r in ku:
    chk(r['ma_nv'] in nv and nv[r['ma_nv']]['ma_dn'] == r['ma_dn'], ('fk ku', r['ma_yeu_cau']))
for r in DB['cham_cong']: chk(r['ma_nv'] in nv and nv[r['ma_nv']]['trang_thai']=='dang_lam', ('fk cc', r['ma_nv']))
# số liệu từng công ty
act = collections.Counter(r['ma_dn'] for r in DB['nhan_vien'] if r['trang_thai']=='dang_lam')
print('dang_lam', dict(act), sum(act.values()))
print('nghi_viec', sum(1 for r in DB['nhan_vien'] if r['trang_thai']=='da_nghi_viec'))
# bất biến khoản ứng
for r in ku:
    if r['trang_thai_xet_duyet'] == 'tu_choi':
        chk(r['so_tien_duyet']==0 and r['ma_giao_dich'] is None and r['trang_thai_thu_hoi'] is None, ('tc', r['ma_yeu_cau']))
        chk(r['tham_nien_luc_ung_thang'] < 3, ('tc tn', r['ma_yeu_cau']))
        continue
    chk(r['so_tien_duyet'] <= min(r['so_tien_yeu_cau'], r['han_muc_luc_ung']) <= 3000000, ('M', r['ma_yeu_cau']))
    chk(r['so_tien_duyet'] >= 500000, ('M<500k', r['ma_yeu_cau'], r['so_tien_duyet']))
    chk(r['so_tien_khau_tru'] == r['so_tien_duyet'] + r['phi'], ('kt', r['ma_yeu_cau']))
    chk(r['so_tien_da_thu'] + r['so_du_no'] == r['so_tien_khau_tru'], ('thu', r['ma_yeu_cau']))
    chk(r['phi'] >= 15000, ('phi', r['ma_yeu_cau']))
    chk(r['ma_giao_dich'] and r['thoi_diem_giai_ngan'] and r['ma_doi_tac'], ('gn', r['ma_yeu_cau']))
    chk((r['ky_luong'] == '2026-11') == (r['trang_thai_thu_hoi'] == 'cho_khau_tru'), ('cho', r['ma_yeu_cau']))
    chk(r['thoi_diem_yeu_cau'] <= '2026-11-27T18:30:00', ('future', r['ma_yeu_cau']))
    e = nv[r['ma_nv']]
    chk(e['ngay_dang_ky'] <= r['thoi_diem_yeu_cau'][:10], ('dk>req', r['ma_yeu_cau'], e['ngay_dang_ky'], r['thoi_diem_yeu_cau']))
    chk(e['ngay_vao_lam'] <= r['thoi_diem_yeu_cau'][:10], ('vl>req', r['ma_yeu_cau']))
    if e['trang_thai']=='da_nghi_viec':
        chk(e['ngay_nghi_viec'] > r['thoi_diem_yeu_cau'][:10], ('nghi<req', r['ma_yeu_cau']))
    if r['ky_luong']=='2026-11':
        chk(cc[r['ma_nv']]['ngay_cong_den_hien_tai'] >= r['ngay_cong_luc_ung'], ('F>cc', r['ma_yeu_cau']))
# mỗi người tối đa 1 yêu cầu / kỳ
cnt = collections.Counter((r['ma_nv'], r['ky_luong']) for r in ku)
chk(max(cnt.values()) == 1, 'trùng yêu cầu/kỳ')
# mã duy nhất
chk(len({r['ma_giao_dich'] for r in ku if r['ma_giao_dich']}) == sum(1 for r in ku if r['ma_giao_dich']), 'mgd trùng')
chk(len({r['so_dien_thoai'] for r in DB['nhan_vien']}) == len(DB['nhan_vien']), 'sdt trùng')
# chấm công
for r in DB['cham_cong']:
    p = r['mau_cham_cong']
    chk(len(p) == 30 and r['ngay_cong_den_hien_tai'] == p.count('X') + p.count('P'), ('cc', r['ma_nv']))
    chk(r['ngay_nghi_co_phep']==p.count('P') and r['ngay_nghi_khong_luong']==p.count('K'), ('cc2', r['ma_nv']))
# persona
p = nv['CN0003']; print('persona', p['ho_ten'], p['so_dien_thoai'], p['ma_dn'], p['luong_thang'], p['tham_nien_thang'], p['ngay_dang_ky'])
c = cc['CN0003']; print(' cong', c['ngay_cong_den_hien_tai'], 'kiem', c['luong_da_kiem'], c['mau_cham_cong'])
for r in ku:
    if r['ma_nv']=='CN0003': print(' ', r['ky_luong'], r['so_tien_yeu_cau'], r['so_tien_duyet'], r['phi'], r['so_tien_khau_tru'], r['so_ngay_ung'], round(r['lai_suat_quy_doi_nam'],3), r['trang_thai_thu_hoi'], r['ngay_khau_tru_thuc_te'])
# thống kê
for ky in ('2026-09','2026-10','2026-11'):
    rs = [r for r in ku if r['ky_luong']==ky]; ap = [r for r in rs if r['so_tien_duyet']>0]
    st = collections.Counter(r['trang_thai_xet_duyet'] for r in rs)
    print(ky, 'yêu cầu', len(rs), dict(st), 'giải ngân', sum(r['so_tien_duyet'] for r in ap), 'phí', sum(r['phi'] for r in ap),
          'APR tb', round(sum(r['lai_suat_quy_doi_nam'] for r in ap)/len(ap),4))
print('thu hồi', collections.Counter((r['ky_luong'], r['trang_thai_thu_hoi']) for r in ku))
print('dư nợ', {k: sum(r['so_du_no'] for r in ku if r['trang_thai_thu_hoi']==k) for k in ('cho_khau_tru','dang_thu_hoi','no_xau')})
print('lý do thu thiếu', collections.Counter(r['ly_do_thu_thieu'] for r in ku))
for r in DB['doanh_nghiep']: print(r['ma_dn'], r['so_nv_dang_ky'], r['tong_nhan_su'], r['ty_le_dang_ky'])
print([ (r['ma_dn'],r['ky_luong'],r['trang_thai'],r['ghi_chu']) for r in DB['doi_soat_ky_luong'] if r['trang_thai']!='cho_ky_luong' and r['trang_thai']!='hoan_du_dung_han'])
print('recon', collections.Counter(r['trang_thai'] for r in DB['doi_soat_doi_tac_ngay']))
for a in DB['canh_bao']: print(a['ma_canh_bao'], a['thoi_diem'], a['muc_do'], a['trang_thai'], a['tieu_de'])
print('P&L', [(r['pham_vi'], r['chi_so'], (round(r['gia_tri']) if r['gia_tri'] is not None else None)) for r in DB['tong_hop'] if r['pham_vi'].startswith('kich_ban') and r['chi_so'] in ('loi_nhuan','hoa_von')])
print('LỖI:', len(errs)); print(errs[:15])
