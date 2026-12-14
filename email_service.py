import json
import re
import smtplib
import ssl
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from email.message import EmailMessage
from email.utils import formataddr, parseaddr


TEACHER_EMAIL_PATTERN = re.compile(r"^[^@\s]+@tc\.gmail\.com$", re.IGNORECASE)


SMTP_SENDER_EMAIL_PATTERN = re.compile(
    r"^[^@\s]+@gmail\.com$",
    re.IGNORECASE,
)


@contextmanager
def smtp_connection(
    smtp_host,
    smtp_port,
    sender_email,
    app_password,
    smtp_factory=smtplib.SMTP,
):
    """Mở kết nối STARTTLS theo đúng quy trình SMTP đang dùng trong Streamlit."""
    with smtp_factory(smtp_host, int(smtp_port), timeout=25) as server:
        server.ehlo()
        server.starttls(context=ssl.create_default_context())
        server.ehlo()
        server.login(sender_email, app_password.replace(" ", ""))
        yield server


def is_valid_teacher_email(value):
    """Kiểm tra email đăng nhập giảng viên thuộc miền giả lập tc.gmail.com."""
    address = parseaddr(value)[1]
    return (
        address == value.strip()
        and TEACHER_EMAIL_PATTERN.fullmatch(address) is not None
    )


def is_valid_smtp_sender_email(value):
    """Chấp nhận Gmail cá nhân @gmail.com làm địa chỉ người gửi SMTP."""
    address = parseaddr(value)[1]
    return (
        address == value.strip()
        and SMTP_SENDER_EMAIL_PATTERN.fullmatch(address) is not None
    )


def is_placeholder_email(value):
    domain = value.rsplit("@", 1)[-1].strip().lower()
    return domain == "example.invalid" or domain.endswith(".invalid")




from html import escape

def alert_email_content(student):
    """Tạo nội dung email theo kết quả đã phân loại bởi hàm trung tâm."""
    name = student["full_name"]
    student_id = student["student_id"]
    course = student["course"]
    absences = student["absence_count"]
    total_sessions = student.get("total_sessions")
    absence_rate = student.get("absence_rate")
    score = student["midterm_score"]

    is_exam = student.get("exam_risk", False)
    is_retake = student.get("retake_risk", False)
    is_double = student.get("is_double_risk", False)

    if is_double:
        subject = "Cảnh báo nghiêm trọng: Nguy cơ cấm thi và học lại học phần"
        guidance = (
            f"Sinh viên có {absences}/{total_sessions} buổi vắng "
            f"(tỷ lệ {absence_rate:.2f}%), đạt ngưỡng nguy cơ cấm thi "
            "(vắng từ 3 buổi hoặc tỷ lệ vắng đạt 20%), và điểm giữa kỳ "
            f"{score:g}/10 thấp hơn ngưỡng 3.0 nên có nguy cơ học lại."
        )
        recommendation = (
            "Sinh viên cần chủ động liên hệ với giảng viên phụ trách để "
            "nắm rõ tình trạng học tập và các quy định của học phần. "
            "Đồng thời, cần nghiêm túc cải thiện kết quả học tập, tham gia "
            "đầy đủ các buổi học còn lại và tìm kiếm sự hỗ trợ học tập "
            "để hạn chế nguy cơ phải học lại."
        )
        color = "#9f313a"

    elif is_exam:
        subject = "Cảnh báo nguy cơ không đủ điều kiện dự thi học phần"

        if absences >= 3:
            exam_reason = (
                f"Số buổi vắng {absences} buổi đạt ngưỡng từ 3 buổi trở lên."
            )
        else:
            exam_reason = (
                f"Tỷ lệ vắng {absence_rate:.2f}% đạt ngưỡng "
                "20% tổng số buổi học."
            )

        guidance = (
            f"Sinh viên có {absences}/{total_sessions} buổi vắng "
            f"({absence_rate:.2f}%). {exam_reason} "
            "Theo quy tắc EduAlert, trường hợp này thuộc nguy cơ cấm thi."
        )
        recommendation = (
            "Sinh viên cần kiểm tra lại tình hình chuyên cần, chủ động "
            "liên hệ với giảng viên phụ trách để trao đổi về tình trạng "
            "vắng học và các quy định liên quan đến điều kiện dự thi. "
            "Đặc biệt, cần tham gia đầy đủ các buổi học còn lại."
        )
        color = "#b36b37"

    elif is_retake:
        subject = "Cảnh báo nguy cơ phải học lại học phần"
        guidance = (
            f"Điểm thi giữa kỳ của sinh viên là {score:g}/10, "
            "thấp hơn ngưỡng cảnh báo 3.0/10; "
            "do đó sinh viên thuộc nguy cơ phải học lại học phần."
        )
        recommendation = (
            "Sinh viên cần chủ động trao đổi với giảng viên để xác định "
            "những nội dung kiến thức còn hạn chế, xây dựng kế hoạch ôn tập "
            "và cải thiện kết quả ở các bài đánh giá tiếp theo. "
            "Nên tích cực tham gia các buổi học và tìm kiếm sự hỗ trợ "
            "khi gặp khó khăn trong quá trình học tập."
        )
        color = "#755ca7"

    else:
        raise ValueError(
            "Không gửi cảnh báo cho sinh viên thuộc nhóm an toàn "
            "hoặc thiếu dữ liệu chuyên cần."
        )

    risk_description = student.get(
        "risk_description",
        student.get("overall_status")
    )

    body = (
        f"Chào {name},\n\n"
        f"EduAlert gửi cảnh báo về tình hình học tập trong học phần {course}.\n\n"
        f"Mã sinh viên: {student_id}\n"
        f"Họ và tên: {name}\n"
        f"Học phần: {course}\n"
        f"Số buổi vắng: {absences}\n"
        f"Tổng số buổi học: {total_sessions}\n"
        f"Tỷ lệ vắng học: {absence_rate:.2f}%\n"
        f"Điểm giữa kỳ: {score:g}/10\n"
        f"Ngưỡng điểm cảnh báo học lại: dưới 3.0/10\n"
        f"Kết quả phân loại: {risk_description}\n\n"
        f"{guidance}\n\n"
        f"Khuyến nghị:\n{recommendation}\n\n"
        "Trân trọng,\n"
        "Giảng viên phụ trách học phần"
    )

    # Escape dữ liệu sinh viên trước khi đưa vào HTML.
    safe_name = escape(str(name))
    safe_student_id = escape(str(student_id))
    safe_course = escape(str(course))
    safe_risk = escape(str(risk_description))
    safe_guidance = escape(guidance)
    safe_recommendation = escape(recommendation)

    html = f"""
    <html>
    <body style="font-family:Arial,sans-serif;color:#263445;line-height:1.6;">
        <h2 style="color:#123b69;">EduAlert</h2>

        <p>Chào <strong>{safe_name}</strong>,</p>

        <p>
            EduAlert gửi cảnh báo về tình hình học tập
            trong học phần <strong>{safe_course}</strong>.
        </p>

        <div style="background:#f5f8fc;padding:16px;
                    border-left:4px solid {color};">
            <p><strong>Mã sinh viên:</strong> {safe_student_id}</p>
            <p><strong>Họ và tên:</strong> {safe_name}</p>
            <p><strong>Học phần:</strong> {safe_course}</p>
            <p><strong>Số buổi vắng:</strong> {absences}</p>
            <p><strong>Tổng số buổi học:</strong> {total_sessions}</p>
            <p><strong>Tỷ lệ vắng học:</strong> {absence_rate:.2f}%</p>
            <p><strong>Điểm giữa kỳ:</strong> {score:g}/10</p>
            <p><strong>Nhóm nguy cơ:</strong> {safe_risk}</p>
        </div>

        <h3 style="color:{color};">Nội dung cảnh báo</h3>
        <p>{safe_guidance}</p>

        <h3 style="color:#123b69;">Khuyến nghị</h3>
        <p>{safe_recommendation}</p>

        <p style="margin-top:24px;">
            Trân trọng,<br>
            <strong>Giảng viên phụ trách học phần</strong>
        </p>
    </body>
    </html>
    """

    return subject, body, html

def send_alert_messages(
    recipients,
    sender_email,
    app_password,
    smtp_host,
    smtp_port,
    smtp_factory=smtplib.SMTP,
    delay_seconds=0,
    sleep=time.sleep,
):
    """Gửi hàng loạt qua STARTTLS theo quy trình SMTP hiện có của Streamlit."""
    results = []
    with smtp_connection(
        smtp_host,
        smtp_port,
        sender_email,
        app_password,
        smtp_factory=smtp_factory,
    ) as server:
        for index, student in enumerate(recipients):
            subject, body, html = alert_email_content(student)
            recipient_key = student.get("recipient_key") or json.dumps(
                [
                    student["student_id"],
                    student["course"],
                    student["email"],
                ],
                ensure_ascii=False,
                separators=(",", ":"),
            )
            message = EmailMessage()
            message["Subject"] = subject
            message["From"] = formataddr(
                ("Hệ thống cảnh báo sớm", sender_email)
            )
            message["To"] = student["email"]

            message.set_content(body)
            message.add_alternative(html, subtype="html")

            try:
                refused = server.send_message(message)
                if refused:
                    results.append(
                        {
                            "student_id": student["student_id"],
                            "recipient_key": recipient_key,
                            "status": "failed",
                            "reason": f"Máy chủ từ chối người nhận: {refused}",
                            "subject": subject,
                            "body": body,
                            "sent_at": datetime.now(timezone.utc).isoformat(),
                        }
                    )
                else:
                    results.append(
                        {
                            "student_id": student["student_id"],
                            "recipient_key": recipient_key,
                            "status": "sent",
                            "reason": "",
                            "subject": subject,
                            "body": body,
                            "sent_at": datetime.now(timezone.utc).isoformat(),
                        }
                    )
            except smtplib.SMTPRecipientsRefused as error:
                results.append(
                    {
                        "student_id": student["student_id"],
                        "recipient_key": recipient_key,
                        "status": "failed",
                        "reason": f"Máy chủ từ chối người nhận: {error}",
                        "subject": subject,
                        "body": body,
                        "sent_at": datetime.now(timezone.utc).isoformat(),
                    }
                )
            except (smtplib.SMTPException, OSError) as error:
                results.append(
                    {
                        "student_id": student["student_id"],
                        "recipient_key": recipient_key,
                        "status": "failed",
                        "reason": f"Lỗi SMTP khi gửi thư: {error}",
                        "subject": subject,
                        "body": body,
                        "sent_at": datetime.now(timezone.utc).isoformat(),
                    }
                )

            if index + 1 < len(recipients) and delay_seconds:
                sleep(delay_seconds)

    return results
