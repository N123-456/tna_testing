queries = {
    1: """
       SELECT COUNT(*) AS total_children
FROM (
    SELECT c.id
    FROM sdn_uat.child c
    JOIN sdn_uat.child_guardian cg 
        ON c.id = cg.childId 
       AND cg.status = 1
    GROUP BY c.id
    HAVING COUNT(cg.guardianId) > 2
) AS sub;

    """,
    2:"""
    SELECT COUNT(childId)
FROM sdn_uat.childAdditionalItem;
WHERE status=1 AND isDeleted=0;""",
3:"""
SELECT COUNT(c.id)
FROM sdn_uat.child c
JOIN sdn_uat.childAttendance a ON c.id = a.childId
LEFT JOIN sdn_uat.childBookingDetail b 
    ON c.id = b.childId 
    AND a.createdDate = b.joiningDate  -- Fix column name if needed
WHERE b.id IS NULL 
    AND a.attendance = 'present'
    AND c.status = 1
    AND c.isDeleted = 0;

""",
4:"""
SELECT COUNT(*) AS total_children
FROM(
SELECT 
    c.id
FROM sdn_uat.child c
JOIN sdn_uat.childBookingDetail b 
    ON c.id = b.childId
WHERE 
    b.status = 1 
    AND b.isDeleted = 0
GROUP BY 
    c.id, 
    b.joiningDate
HAVING COUNT(*) > 1) AS sub;
""",
5:"""
SELECT 
   COUNT(c.id) AS late_children,
FROM sdn_uat.child c
JOIN sdn_uat.childAttendance a ON c.id = a.childId
JOIN sdn_uat.branch b ON c.branchId = b.id
WHERE c.status=1 AND c.isDeleted=0 AND a.timeOut > b.closingTime;
""",
6:"""
SELECT COUNT(c.id) AS funded_children
FROM sdn_uat.child c
JOIN sdn_uat.childFinanceDetail a ON c.id = a.childId
WHERE  a.type=’funded’ a.status = 1 AND a.isDeleted=0;
""",
7:"""
SELECT COUNT(*) AS funded_children
FROM sdn_uat.child c
JOIN sdn_uat.childFinanceDetail a ON c.id = a.childId
WHERE a.status=1 AND a.isDeleted=0 AND a.type = 'funded'
""",
8:"""
SELECT 
    COUNT(c.id) AS total_children
FROM sdn_uat.child c
JOIN childFinanceDetail f ON f.childId = c.id
WHERE f.status=1 AND f.isDeleted=0 AND f.fundedFinanceHoursPerWeek > 0;
""",
9:"""
SELECT 
COUNT(c.id) AS total_children
FROM sdn_uat.child c
JOIN sdn_uat.invoice i 
  ON i.childId=c.id
WHERE i.status=1 AND i.isDeleted=0 AND i.totalFundings > 0
  AND c.isChildEligibleForDiscount = 0;
""",
10:"""
SELECT COUNT(c.id)
FROM sdn_uat.child c
JOIN sdn_uat.invoice i 
  ON i.childId=c.id
WHERE i.status=1 AND i.isDeleted=0 AND i.totalFundings > 0
  AND c.activeBooking = 0;
"""
}