using System.Text.Json.Serialization;

namespace OcrWebClient.Models
{
    public class DetectionItem
    {
        [JsonPropertyName("text")]
        public string Text { get; set; } = string.Empty;

        [JsonPropertyName("confidence")]
        public float Confidence { get; set; }
    }

    public class OcrResultViewModel
    {
        [JsonPropertyName("base64_image")]
        public string Base64Image { get; set; } = string.Empty;

        [JsonPropertyName("detections")]
        public List<DetectionItem> Detections { get; set; } = new();

        public string FullText => string.Join(" ", Detections.Select(d => d.Text));
    }
}