import icon_word from "@/assets/icons/icon-file-word.png";
import icon_excel from "@/assets/icons/icon-file-excel.png";
import icon_pdf from "@/assets/icons/icon-file-pdf.png";
import icon_txt from "@/assets/icons/icon-file-text.png";
import icon_ppt from "@/assets/icons/icon-file-powerpoint.png";
import icon_zip from "@/assets/icons/icon-file-zip.png";
import icon_audio from "@/assets/icons/icon-file-audio.png";
import icon_video from "@/assets/icons/icon-file-video.png";
import icon_image from "@/assets/icons/icon-file-image.png";
import icon_any from "@/assets/icons/icon-file-generic.png";

import Constants from "@/utils/Constants";

export function getFileIcon(fileName, fileUrl) {
  var result = icon_any;
  try {
    var ext = "." + fileName.split('.').pop().toLowerCase();
    //console.log("getFileIcon - extension: ", ext);
    if (Constants.FileExtensions.IMAGE.includes(ext)) {
      result = fileUrl || icon_image;
    }
    else {
      if (Constants.FileExtensions.WORD.includes(ext)) {
        result = icon_word;
      }
      else if (Constants.FileExtensions.EXCEL.includes(ext)) {
        result = icon_excel;
      }
      else if (Constants.FileExtensions.PDF.includes(ext)) {
        result = icon_pdf;
      }
      else if (Constants.FileExtensions.POWERPOINT.includes(ext)) {
        result = icon_ppt;
      }
      else if (Constants.FileExtensions.TEXT.includes(ext)) {
        result = icon_txt;
      }
      else if (Constants.FileExtensions.ZIP.includes(ext)) {
        result = icon_zip;
      }
      else if (Constants.FileExtensions.AUDIO.includes(ext)) {
        result = icon_audio;
      }
      else if (Constants.FileExtensions.VIDEO.includes(ext)) {
        result = icon_video;
      }
    }
  }
  catch (e) {
    console.error("Error setting file status: ", e);
  }
  return result;
}