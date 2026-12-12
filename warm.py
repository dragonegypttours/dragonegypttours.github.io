import pathlib

Z = '如果这趟旅程让您满意，欢迎花一分钟给我们留一句话。谢谢您的支持，期待下次再见！'
E = ('If this trip made you happy, we would love a sentence from you. '
     'Thank you for your support, and we hope to see you again.')
J = [
 ('rate-us.html', '打印这一页放在车上或酒店前台，客人扫码就能评价。', Z,
  '龙腾埃及 Dragon Egypt Tours · WhatsApp / 电话 +20 109 201 5849 · 微信 F1108442475'),
 ('en/rate-us.html', 'Print this page for the car or the hotel desk, and guests can scan it.', E,
  'Dragon Egypt Tours · WhatsApp / phone +20 109 201 5849 · WeChat F1108442475'),
]
for f, old, warm, line in J:
    p = pathlib.Path(f)
    s = p.read_text('utf-8')
    a = '<p class="note rate-print">' + old + '</p>'
    b = '<p class="print-only">' + line + '</p>'
    assert s.count(a) == 1 and s.count(b) == 1, f
    s = s.replace(a, '<p class="note rate-print">' + warm + '</p>')
    s = s.replace(b, '<p class="print-only"><b>' + warm + '</b>' + line + '</p>')
    s = s.replace(
        ' .print-only{display:block;margin:10mm 0 0;font-size:11pt}',
        ' .rate-print{display:none!important}\n'
        ' .print-only{display:block;margin:10mm 0 0;font-size:11pt}\n'
        ' .print-only b{display:block;font-size:12.5pt;margin:0 0 4mm}')
    p.write_text(s, 'utf-8')
    print('ok', f)
