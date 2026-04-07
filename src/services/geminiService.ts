import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

export interface GeneratedImage {
  url: string;
  prompt: string;
}

export async function generateImage(prompt: string): Promise<GeneratedImage> {
  try {
    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash-image',
      contents: {
        parts: [
          {
            text: prompt,
          },
        ],
      },
    });

    if (!response.candidates || response.candidates.length === 0) {
      throw new Error("No image generated. Please try a different prompt.");
    }

    const parts = response.candidates[0].content.parts;
    let base64Data: string | undefined;

    for (const part of parts) {
      if (part.inlineData) {
        base64Data = part.inlineData.data;
        break;
      }
    }

    if (!base64Data) {
      // Sometimes the model might return text explaining why it couldn't generate the image
      const textPart = parts.find(p => p.text);
      if (textPart?.text) {
        throw new Error(textPart.text);
      }
      throw new Error("Failed to extract image data from response.");
    }

    return {
      url: `data:image/png;base64,${base64Data}`,
      prompt: prompt
    };
  } catch (error) {
    console.error("Error generating image:", error);
    if (error instanceof Error) {
      throw error;
    }
    throw new Error("An unexpected error occurred while generating the image.");
  }
}
