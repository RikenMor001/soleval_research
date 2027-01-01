
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_10_2 {

    function pack_2_10(bytes2 left, bytes10 right) internal pure returns (bytes12 result) {
    return bytes12(left) | (bytes12(right) >> 16);
}

    
    function pack(
        bytes2 left,
        bytes10 right
    ) external pure returns (bytes12) {
        return pack_2_10(left, right);
    }


}
