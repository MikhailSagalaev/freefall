Add-Type -AssemblyName System.Speech
$s=[System.Speech.Synthesis.SpeechSynthesizer]::new()
$format=[System.Speech.AudioFormat.SpeechAudioFormatInfo]::new(24000,16,1)
foreach($line in Get-Content prompts.jsonl -Encoding UTF8){
 $p=$line|ConvertFrom-Json
 $s.SelectVoice($(if($p.lang -eq "ru"){"Microsoft Irina Desktop"}else{"Microsoft Zira Desktop"}))
 $s.SetOutputToWaveFile([IO.Path]::GetFullPath("$pwd/wav/"+$p.id+".wav"),$format)
 $s.Speak($p.prompt)
 $s.SetOutputToNull()
}
$s.Dispose()
