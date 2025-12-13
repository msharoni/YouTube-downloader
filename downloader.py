import os
import sys
from pytube import Playlist
from moviepy.editor import AudioFileClip

def download_playlist(url, output_folder="downloads"):
    # Create output folder if needed
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    print(f"\nLoading playlist...")
    playlist = Playlist(url)

    videos = playlist.videos
    total = len(videos)

    if total == 0:
        print("No videos found in playlist.")
        return

    print(f"Found {total} videos.\n")
    print(videos)
    for i, video in enumerate(videos, start=1):
        print(f"[{i}/{total}] Downloading: {video.title}")

        # Download audio only
        stream = video.streams.filter(only_audio=True).first()
        temp_file = stream.download(output_path=output_folder)

        # Convert to MP3
        mp3_file = os.path.splitext(temp_file)[0] + ".mp3"
        print(f" Converting to mp3...")

        clip = AudioFileClip(temp_file)
        clip.write_audiofile(mp3_file, verbose=False, logger=None)
        clip.close()

        os.remove(temp_file)

        print(f" Saved: {mp3_file}\n")

    print("All downloads completed successfully!")


if __name__ == "__main__":
    
    playlist_url = "https://youtube.com/playlist?list=PLZnGaLGN8oDCiqrI45qq2ER_xo6oTiOay&si=wFMlNNQYH6Yn4wcU"#input("enter the playlist url: ")
    download_playlist(playlist_url)


// get "now" in Israel time
function nowInIsrael() {
  const now = new Date();
  const israelString = now.toLocaleString('en-US', {
    timeZone: 'Asia/Jerusalem',
    hour12: false
  });
  return new Date(israelString);
}


// generate random Sunday morning time (9–12) in Israel
function randomSundayMorningIsrael() {
  const now_israel = nowInIsrael();

  const day = now_israel.getDay(); // 0 = Sunday
  const daysUntilSunday = (7 - day) % 7;

  const sunday = new Date(
    now_israel.getFullYear(),
    now_israel.getMonth(),
    now_israel.getDate() + daysUntilSunday,
    9, 0, 0, 0
  );

  // rand num of ms between 9:00–12:00
  const hours_added = 3;
  const randomMs = Math.floor(Math.random() * hours_added * 60 * 60 * 1000);
  sunday.setTime(sunday.getTime() + randomMs);

  // Convert Israel-local date back to UTC 
  const targetUtc = new Date(
    sunday.toLocaleString('en-US', { timeZone: 'UTC' })
  );

  const delayMs = targetUtc.getTime() - Date.now();

  return {
    delayMs,
    sunday
  };
}

async function testRandomSundayIsrael() {
  while (true) {
    const nowIL = nowInIsrael();
    const { delayMs, targetTimeIL } = randomSundayMorningIsrael();

    console.log(`Current time Israel: ${formatIsraelTime(nowIL)}`);
    console.log(`Random delay (seconds): ${Math.floor(delayMs / 1000)}`);
    console.log(`Target time Israel: ${formatIsraelTime(targetTimeIL)}`);
    console.log("Waiting...\n");

    await sleep(delayMs);

    console.log(
      `Reached target time Israel! It's now: ${formatIsraelTime(new Date())}\n`
    );
  }
}

