def sec1_running_total(db):
    """Section 1 (30 pts): คืน [(store, tx_id, running_total), ...] จากตาราง pos_tx
    ใช้ SUM(amount) OVER (PARTITION BY store ORDER BY day, tx_id) เรียงตาม store, day, tx_id
    """
    raise NotImplementedError


def sec2_net_and_quarantine(rows):
    """Section 2 (35 pts): แยกแถวที่ store ว่างหรือ amount แปลงเป็น int ไม่ได้เข้า rejects
    อนุญาตให้ amount เป็นลบได้ (refund) คืน (dict_net_by_store, reject_count)
    """
    raise NotImplementedError


def sec3_assign_clusters(points, centroids):
    """Section 3 (35 pts): คืน list[int] ของ index centroid ที่ใกล้ที่สุดสำหรับแต่ละจุดใน points
    ใช้ squared Euclidean distance (หากระยะเท่ากันเลือก index น้อยกว่า)
    """
    raise NotImplementedError
