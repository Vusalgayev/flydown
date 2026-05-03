from flask import Flask, render_template, request, redirect
import yt_dlp

app = Flask(__name__)

@app.route('/')
def ana_sayfa():
    return render_template('index.html')

@app.route('/indir', methods=['POST'])
def indir():
    video_url = request.form.get('url')
    
    # Desteklenen siteler için ayarlar
    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'no_warnings': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Video bilgilerini al ama indirme yapma
            info = ydl.extract_info(video_url, download=False)
            url = info.get('url')
            
            # Kullanıcıyı direkt video dosyasının olduğu adrese gönder
            return redirect(url)
    except Exception as e:
        return f'''
        <div style="text-align:center; margin-top:50px; font-family:sans-serif;">
            <h2>Hata Oluştu!</h2>
            <p>Bu bağlantıdan video çekilemedi. Lütfen linkin doğru ve herkese açık olduğunu kontrol edin.</p>
            <a href="/">Geri Dön</a>
        </div>
        '''

if __name__ == '__main__':
    # host='0.0.0.0' sayesinde telefonunla bağlanabilirsin
    app.run(host='0.0.0.0', port=5000, debug=True)