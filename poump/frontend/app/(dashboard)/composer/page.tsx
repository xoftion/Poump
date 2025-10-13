"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import { Label } from "@/components/ui/label";
import { Separator } from "@/components/ui/separator";
import { Image as ImageIcon, Send, Clock, Save } from "lucide-react";
import { usePosts } from "@/hooks/use-posts";
import { useState } from "react";

export default function ComposerPage() {
  const [caption, setCaption] = useState("");
  const [imageUrl, setImageUrl] = useState("");
  const { createPost } = usePosts();

  const handleCreatePost = () => {
    createPost({
      platform: "instagram", // or get from a selector
      caption,
      image_url: imageUrl,
    });
  };

  return (
    <div className="grid gap-6 lg:grid-cols-3">
      <div className="lg:col-span-2">
        <Card>
          <CardHeader>
            <CardTitle>Create a new post</CardTitle>
          </CardHeader>
          <CardContent className="space-y-6">
            <div className="space-y-2">
              <Label htmlFor="caption">Caption</Label>
              <Textarea
                id="caption"
                placeholder="What's on your mind?"
                className="min-h-[200px]"
                value={caption}
                onChange={(e) => setCaption(e.target.value)}
              />
            </div>
            <div className="space-y-2">
              <Label>Image</Label>
              <div className="flex items-center space-x-4">
                <Button variant="outline">
                  <ImageIcon className="mr-2 h-4 w-4" />
                  Add Image
                </Button>
                <Button variant="outline">
                  Generate with AI
                </Button>
              </div>
            </div>
            <Separator />
            <div className="flex justify-end space-x-2">
              <Button variant="outline">
                <Save className="mr-2 h-4 w-4" />
                Save Draft
              </Button>
              <Button variant="outline">
                <Clock className="mr-2 h-4 w-4" />
                Schedule
              </Button>
              <Button onClick={handleCreatePost}>
                <Send className="mr-2 h-4 w-4" />
                Publish Now
              </Button>
            </div>
          </CardContent>
        </Card>
      </div>
      <div className="lg:col-span-1">
        <Card>
          <CardHeader>
            <CardTitle>Preview</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="aspect-square w-full rounded-md bg-gray-200 dark:bg-gray-700">
              {imageUrl && <img src={imageUrl} alt="preview" className="w-full h-full object-cover" />}
            </div>
            <div className="mt-4">
              <p className="text-sm text-gray-800 dark:text-gray-200">
                {caption || "This is a preview of your post's caption. It will be displayed below the image on Instagram and Facebook, and as the main text on Threads."}
              </p>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}